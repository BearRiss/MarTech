"""Orchestrator.

    python ingest/run.py doctor                     # soi sức khoẻ vault
    python ingest/run.py selftest                   # chứng minh Stage 2+3, không cần LLM
    python ingest/run.py extract --source SRC-0001  # chạy thật (cần HERMES_API_KEY)
    python ingest/run.py extract --all --limit 3
    python ingest/run.py review                     # sinh lại queue/staging-review.md
    python ingest/run.py promote <id>... | --all-verified
"""

import argparse
import json
import re
import sys
from pathlib import Path

if __package__ in (None, ""):  # cho phép chạy trực tiếp: python ingest/run.py
    sys.path.insert(0, str(Path(__file__).parent.parent))
    __package__ = "ingest"

from ingest.extract import (  # noqa: E402
    API_BASE,
    MODEL,
    ExtractError,
    extract_from_source,
    ping,
)
from ingest.schema import (  # noqa: E402
    FINDINGS_FILE,
    STAGING_FILE,
    VAULT_ROOT,
    load_canonical,
    load_sources_index,
    read_jsonl,
    resolve_path,
)
from ingest.stage import (  # noqa: E402
    append_rebuttal,
    batch_report,
    promote,
    stage_findings,
    write_review_queue,
)
from ingest.verify import verify_quote  # noqa: E402

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")  # console Windows mặc định cp1252
    except AttributeError:
        pass


def find_stray_clips() -> list:
    """Tìm file clip lạc chỗ — clip có frontmatter `source:` mà nằm ngoài raw/.

    Bối cảnh: Obsidian Web Clipper mặc định ghi vào `Clippings/`, trong khi §18
    quy định đích là `raw/articles/`. Lần trước 12 file dồn im lặng suốt 2 ngày
    mới bị phát hiện. Cổng này để lộ ngay từ lần doctor kế tiếp.
    """
    strays = []
    skip = {".git", ".obsidian", "__pycache__", "node_modules", "raw"}
    for path in VAULT_ROOT.rglob("*.md"):
        rel = path.relative_to(VAULT_ROOT)
        if rel.parts and rel.parts[0] in skip:
            continue
        try:
            head = path.read_text(encoding="utf-8", errors="replace")[:400]
        except OSError:
            continue
        if not head.lstrip("﻿").startswith("---"):
            continue
        # frontmatter kiểu Web Clipper: có source: <url>
        if re.search(r"^source:\s*\"?https?://", head, re.MULTILINE):
            strays.append(rel)
    return sorted(strays)


def cmd_doctor(args) -> int:
    index = load_sources_index()
    ok, broken = [], []
    for sid in sorted(index):
        try:
            resolve_path(sid)
            ok.append(sid)
        except FileNotFoundError as e:
            broken.append((sid, str(e)))

    print(f"SOURCES: {len(ok)}/{len(index)} resolve được")
    for sid, err in broken:
        declared = Path(index[sid])
        print(f"  ✗ {sid}: {declared}")
        for alt in ("Clippings", "raw/notes", "raw/research", "raw/transcripts", "raw/articles"):
            cand = Path(alt) / declared.name
            if (VAULT_ROOT / cand).exists():
                print(f"      -> file thật nằm ở: {cand}")
                break

    problems = 0
    for label, path in (("findings.jsonl", FINDINGS_FILE), ("staging", STAGING_FILE)):
        recs = read_jsonl(path)
        legacy = new = bad = 0
        for rec in recs:
            loc = rec.get("locator")
            if not isinstance(loc, dict):
                legacy += 1
                continue
            new += 1
            try:
                text = load_canonical(loc["source_id"])
                expect = rec.get("source_text", rec.get("quote"))
                if text[loc["start"]:loc["end"]] != expect:
                    bad += 1
                    print(f"  ✗ {label} {rec.get('id', '?')[:12]}: BẤT BIẾN VỠ")
            except Exception as e:  # noqa: BLE001
                bad += 1
                print(f"  ✗ {label} {rec.get('id', '?')[:12]}: {type(e).__name__} {e}")
        problems += bad
        print(
            f"{label}: {len(recs)} record — {new} có offset ({new - bad} thoả bất biến), "
            f"{legacy} locator kiểu cũ (không kiểm được), {bad} lỗi"
        )

    problems += len(broken)

    # Cổng chặn clip lạc chỗ (§18 + DEC-0007)
    strays = find_stray_clips()
    if strays:
        problems += len(strays)
        print(f"\n⚠ {len(strays)} file clip nằm NGOÀI raw/ — Web Clipper đang trỏ sai chỗ:")
        for rel in strays[:15]:
            print(f"  ✗ {rel}")
        if len(strays) > 15:
            print(f"  … và {len(strays) - 15} file nữa")
        print("  → Sửa Note location của template trong Obsidian Web Clipper thành"
              " `raw/articles`,\n    rồi chuyển các file trên vào raw/articles/ và bổ sung sources.jsonl.")
    else:
        # CHỈ khẳng định điều thật sự kiểm được: hiện không có file lạc chỗ.
        # Không suy ra "clipper đã cấu hình đúng" — cấu hình đó nằm trong
        # storage của extension trên trình duyệt, script này không đọc.
        print("\nClip lạc chỗ: không phát hiện file nào ngoài raw/")

    print("\nKẾT LUẬN:", "SẠCH" if problems == 0 else f"{problems} vấn đề cần xử lý")
    return 0 if problems == 0 else 1


def cmd_migrate(args) -> int:
    """Nâng locator kiểu cũ ('file.md#L55') lên char-offset bằng chính engine verify.

    Mặc định CHỈ IN RA, không ghi. Thêm --write mới sửa findings.jsonl.
    """
    recs = read_jsonl(FINDINGS_FILE)
    upgraded, flagged, failed = [], [], []

    for rec in recs:
        if isinstance(rec.get("locator"), dict):
            continue
        sid, quote = rec.get("source_id"), rec.get("quote")
        if not sid or not quote:
            failed.append((rec.get("id"), "thiếu source_id/quote"))
            continue
        try:
            verdict = verify_quote(sid, quote)
        except FileNotFoundError as e:
            failed.append((rec.get("id"), str(e)))
            continue
        status = verdict["verify_status"]
        entry = (rec, verdict)
        if status == "verified":
            upgraded.append(entry)
        elif status == "rejected":
            failed.append((rec.get("id"), f"rejected ratio={verdict['fuzzy_ratio']}"))
        else:
            flagged.append(entry)

    print(f"findings.jsonl: {len(recs)} record")
    print(f"  ✅ nâng được ngay (verified) : {len(upgraded)}")
    print(f"  ⚠  cần soi ({'altered/ambiguous'}) : {len(flagged)}")
    print(f"  ❌ không nâng được           : {len(failed)}")
    for rec, v in flagged:
        loc = v["locator"]
        print(f"     - {rec.get('id')} {v['verify_status']} ratio={v['fuzzy_ratio']} @{loc['start']}–{loc['end']}")
        print(f"       quote : {rec['quote'][:90]}")
        print(f"       nguồn : {v['source_text'][:90]}")
    for rid, why in failed:
        print(f"     - {rid}: {why}")

    if not args.write:
        print("\n(dry-run — chưa ghi gì. Thêm --write để cập nhật findings.jsonl)")
        return 0

    backup = FINDINGS_FILE.with_suffix(".jsonl.bak")
    backup.write_text(FINDINGS_FILE.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    by_id = {id(rec): v for rec, v in upgraded}
    out = []
    for rec in recs:
        v = by_id.get(id(rec))
        if v:
            rec["legacy_locator"] = rec["locator"]
            rec["locator"] = v["locator"]
            rec["source_text"] = v["source_text"]
            rec["verify_status"] = "verified"
            rec["fuzzy_ratio"] = 1.0
        out.append(rec)
    with open(FINDINGS_FILE, "w", encoding="utf-8", newline="\n") as f:
        for rec in out:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"\nĐã ghi {len(upgraded)} record (backup: {backup.name})")
    return 0


def cmd_ping(args) -> int:
    """Thử endpoint + key TRƯỚC khi chạy extract, để không debug 401 giữa chừng."""
    print(f"Endpoint : {API_BASE}")
    print(f"Model    : {MODEL}")
    res = ping()
    if res["ok"]:
        print(f"Auth     : OK — {res['detail']}")
        if res["models"]:
            print("Model khả dụng:")
            for m in res["models"][:30]:
                mark = "  <-- đang dùng" if m == MODEL else ""
                print(f"  - {m}{mark}")
            if MODEL not in res["models"]:
                print(f"\n⚠ '{MODEL}' KHÔNG có trong danh sách trên. "
                      f"Đặt HERMES_MODEL='<tên đúng>' trước khi extract.")
        return 0
    print(f"Auth     : THẤT BẠI — {res['detail']}")
    return 1


def cmd_selftest(args) -> int:
    """Chạy Stage 2+3 với 'model giả' để chứng minh đường ống, không đụng staging thật."""
    tmp_stage = Path(args.out or "knowledge/findings-staging.selftest.jsonl")
    tmp_reject = tmp_stage.with_name("findings-rejected.selftest.jsonl")
    for p in (tmp_stage, tmp_reject):
        if p.exists():
            p.unlink()

    sources = [s for s in sorted(load_sources_index()) if _resolvable(s)][: args.sources]
    proposals = []
    for sid in sources:
        text = load_canonical(sid)
        paras = [p.strip() for p in text.split("\n\n") if 100 <= len(p.strip()) <= 500]
        paras = [p for p in paras if text.count(p) == 1][:4]
        if len(paras) < 4:
            continue
        proposals += [
            {"source_id": sid, "quote": paras[0], "observation": "copy nguyên văn"},
            {"source_id": sid, "quote": paras[1].replace(" ", "  ", 1), "observation": "lệch whitespace"},
            {"source_id": sid, "quote": _mutate_words(paras[2]), "observation": "đổi vài chữ"},
            {"source_id": sid, "quote": "Theo khảo sát của McKinsey 2025, 91% agent tự chủ bị loại bỏ sau ba tháng.", "observation": "bịa hoàn toàn"},
        ]

    stats = stage_findings(proposals, model="selftest-fake-model", staging_path=tmp_stage, rejected_path=tmp_reject)
    print(batch_report(stats, model="selftest (model giả)"))
    print()

    expect = {"verified": len(sources), "altered": len(sources) * 2, "rejected": len(sources)}
    got = {k: stats[k] for k in expect}
    print("Kỳ vọng:", expect)
    print("Thực tế:", got)
    passed = got == expect and stats["invalid"] == 0
    print("\nSELFTEST:", "PASS ✅" if passed else "FAIL ❌")
    print(f"(staging tạm: {tmp_stage} — xoá được, không phải dữ liệu thật)")
    return 0 if passed else 1


def _resolvable(sid: str) -> bool:
    try:
        resolve_path(sid)
        return True
    except FileNotFoundError:
        return False


def _mutate_words(para: str) -> str:
    words = para.split()
    for i in range(len(words) // 3, min(len(words), len(words) // 3 + max(1, len(words) // 7))):
        words[i] = "xyzzy"
    return " ".join(words)


def cmd_extract(args) -> int:
    if args.all:
        sources = [s for s in sorted(load_sources_index()) if _resolvable(s)]
    elif args.source:
        sources = list(args.source)
    else:
        print("Cần --source SRC-0001 hoặc --all", file=sys.stderr)
        return 2

    all_proposals = []
    for sid in sources:
        print(f"[extract] {sid} …", flush=True)
        try:
            props = extract_from_source(
                sid,
                limit_chunks=args.limit,
                max_findings=args.max_findings,
                on_chunk=lambda i, n, k: print(f"    chunk {i + 1}/{n}: {k} đề xuất", flush=True),
            )
        except ExtractError as e:
            print(f"    ✗ {e}", file=sys.stderr)
            return 1
        print(f"    -> {len(props)} đề xuất")
        all_proposals += props

    if not all_proposals:
        print("Không có đề xuất nào.")
        return 0

    stats = stage_findings(all_proposals, model=MODEL)
    print()
    print(batch_report(stats, model=MODEL))
    n_rebuttal = append_rebuttal(stats["staged"])
    if n_rebuttal:
        print(f"  {n_rebuttal} record có `contradicts` -> queue/rebuttal-review.md")
    pending = write_review_queue()
    print(f"  queue/staging-review.md: {pending} record chờ BOSS duyệt")
    return 0


def cmd_review(args) -> int:
    pending = write_review_queue()
    print(f"queue/staging-review.md đã cập nhật — {pending} record chờ duyệt")
    return 0


def cmd_promote(args) -> int:
    ids = list(args.ids)
    if args.all_verified:
        ids += [
            r["id"] for r in read_jsonl(STAGING_FILE)
            if r.get("verify_status") == "verified"
            and not r.get("reviewed")
            and not r.get("needs_review")
        ]
    if not ids:
        print("Không có id nào để promote.", file=sys.stderr)
        return 2
    res = promote(ids)
    print(f"Đã promote {res['promoted']} record sang {FINDINGS_FILE.name}")
    for rec in res["records"]:
        tag = " (đã chữa quote về đúng nguồn)" if rec.get("healed") else ""
        print(f"  - {rec['id'][:12]} {rec['locator']['source_id']}{tag}")
    write_review_queue()
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="ingest/run.py", description="LLM-extract -> code-verify -> staging")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("doctor", help="kiểm tra nguồn + bất biến toàn vault").set_defaults(fn=cmd_doctor)
    sub.add_parser("ping", help="thử endpoint + API key + liệt kê model").set_defaults(fn=cmd_ping)

    p = sub.add_parser("selftest", help="chứng minh Stage 2+3 không cần LLM")
    p.add_argument("--sources", type=int, default=3)
    p.add_argument("--out")
    p.set_defaults(fn=cmd_selftest)

    p = sub.add_parser("extract", help="chạy Stage 1+2+3 thật")
    p.add_argument("--source", action="append")
    p.add_argument("--all", action="store_true")
    p.add_argument("--limit", type=int, default=0, help="giới hạn số chunk mỗi nguồn")
    p.add_argument("--max-findings", type=int, default=3)
    p.set_defaults(fn=cmd_extract)

    p = sub.add_parser("migrate", help="nâng locator kiểu cũ lên char-offset")
    p.add_argument("--write", action="store_true", help="thực sự ghi (mặc định dry-run)")
    p.set_defaults(fn=cmd_migrate)

    sub.add_parser("review", help="sinh lại hàng chờ duyệt").set_defaults(fn=cmd_review)

    p = sub.add_parser("promote", help="đưa record đã duyệt sang findings.jsonl")
    p.add_argument("ids", nargs="*")
    p.add_argument("--all-verified", action="store_true")
    p.set_defaults(fn=cmd_promote)

    args = ap.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
