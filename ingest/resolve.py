"""Click-to-source resolver — USP của knowledge pack.

Đưa vào một finding id, trả về ĐÚNG span ký tự trong file nguồn, kèm bằng
chứng rằng span đó khớp quote từng ký tự.

Đây là cài đặt THAM CHIẾU của bất biến .hermes.md §31.1:

    load_canonical(source_id)[start:end] == quote

Mọi consumer (UI, viewer, export) phải canonical-hoá y hệt trước khi cắt
chuỗi — đọc UTF-8 tường minh, strip BOM, CRLF/CR -> LF. Cắt trên byte thô
của file sẽ lệch offset trên mọi máy Windows.

    python ingest/resolve.py <finding-id>
    python ingest/resolve.py <finding-id> --json --context 200
    python ingest/resolve.py --source SRC-0001 --start 1064 --end 1226
    python ingest/resolve.py --check-all      # audit toàn bộ pack
"""

import argparse
import json
import sys
import urllib.parse
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).parent.parent))
    __package__ = "ingest"

from ingest.schema import (  # noqa: E402
    FINDINGS_FILE,
    STAGING_FILE,
    VAULT_ROOT,
    load_canonical,
    read_jsonl,
    resolve_path,
)

DEFAULT_CONTEXT = 240


class ResolveError(LookupError):
    pass


def _all_records() -> list:
    """findings.jsonl trước, rồi staging — findings là nguồn đã duyệt."""
    return read_jsonl(FINDINGS_FILE) + read_jsonl(STAGING_FILE)


def find_record(finding_id: str) -> dict:
    """Tra theo id đầy đủ hoặc tiền tố (>= 6 ký tự). Nhập nhằng thì báo lỗi."""
    records = _all_records()
    exact = [r for r in records if r.get("id") == finding_id]
    if exact:
        return exact[0]
    if len(finding_id) < 6:
        raise ResolveError(f"Tiền tố '{finding_id}' quá ngắn — cần ít nhất 6 ký tự")
    prefix = [r for r in records if str(r.get("id", "")).startswith(finding_id)]
    if not prefix:
        raise ResolveError(f"Không tìm thấy finding nào có id bắt đầu bằng '{finding_id}'")
    if len(prefix) > 1:
        ids = ", ".join(r["id"][:12] for r in prefix[:5])
        raise ResolveError(f"Tiền tố '{finding_id}' khớp {len(prefix)} record: {ids}…")
    return prefix[0]


def line_col(text: str, offset: int) -> tuple:
    """Đổi char-offset -> (dòng, cột), 1-based, để nhảy vào editor."""
    line = text.count("\n", 0, offset) + 1
    col = offset - (text.rfind("\n", 0, offset) + 1) + 1
    return line, col


def obsidian_uri(rel_path: Path) -> str:
    vault = urllib.parse.quote(VAULT_ROOT.name)
    target = urllib.parse.quote(str(rel_path).replace("\\", "/"))
    return f"obsidian://open?vault={vault}&file={target}"


def resolve_span(source_id: str, start: int, end: int, quote: str = None,
                 context: int = DEFAULT_CONTEXT) -> dict:
    """Cắt span trên text đã canonical-hoá + kiểm bất biến."""
    text = load_canonical(source_id)
    if not isinstance(start, int) or not isinstance(end, int):
        raise ResolveError(f"offset không phải số nguyên: {start!r}, {end!r}")
    if start < 0 or end > len(text) or end < start:
        raise ResolveError(
            f"offset [{start}:{end}] nằm ngoài nguồn dài {len(text)} ký tự"
        )

    resolved = text[start:end]
    path = resolve_path(source_id)
    rel = path.relative_to(VAULT_ROOT)
    sl, sc = line_col(text, start)
    el, ec = line_col(text, end)

    return {
        "source_id": source_id,
        "path": str(rel).replace("\\", "/"),
        "start": start,
        "end": end,
        "length": end - start,
        "line": sl,
        "col": sc,
        "end_line": el,
        "end_col": ec,
        "resolved_text": resolved,
        "quote": quote,
        # bằng chứng: span cắt ra có khớp quote từng ký tự không
        "match": None if quote is None else (resolved == quote),
        "before": text[max(0, start - context):start],
        "after": text[end:end + context],
        "source_length": len(text),
        "obsidian_uri": obsidian_uri(rel),
    }


def resolve(finding_id: str, context: int = DEFAULT_CONTEXT) -> dict:
    """Resolve một finding theo id."""
    rec = find_record(finding_id)
    loc = rec.get("locator")
    if not isinstance(loc, dict):
        raise ResolveError(
            f"{rec.get('id')}: locator kiểu cũ ({loc!r}) chưa có char-offset. "
            f"Chạy `python ingest/run.py migrate` để nâng cấp."
        )
    out = resolve_span(
        loc["source_id"], loc["start"], loc["end"],
        quote=rec.get("quote"), context=context,
    )
    out["id"] = rec["id"]
    out["observation"] = rec.get("observation")
    out["verify_status"] = rec.get("verify_status")
    out["reviewed"] = rec.get("reviewed", False)
    return out


def check_all() -> dict:
    """Audit: MỌI finding còn hiệu lực phải resolve đúng ký tự. Lời hứa của pack.

    Record `status: superseded` (đã bị thay thế) không tính vào độ phủ — nó
    được giữ lại chỉ để làm vết audit, không phải bằng chứng đang dùng.
    """
    stats = {"total": 0, "ok": 0, "broken": [], "legacy": 0, "error": [], "superseded": 0}
    for rec in _all_records():
        stats["total"] += 1
        if rec.get("status") == "superseded":
            stats["superseded"] += 1
            continue
        loc = rec.get("locator")
        if not isinstance(loc, dict):
            stats["legacy"] += 1
            continue
        try:
            res = resolve_span(loc["source_id"], loc["start"], loc["end"], rec.get("quote"), context=0)
        except (ResolveError, FileNotFoundError) as e:
            stats["error"].append((rec.get("id"), str(e)))
            continue
        if res["match"]:
            stats["ok"] += 1
        else:
            stats["broken"].append((rec.get("id"), loc["source_id"], res["resolved_text"][:60], (rec.get("quote") or "")[:60]))
    return stats


# --- CLI --------------------------------------------------------------------

def _render(res: dict, context: int) -> str:
    head = res.get("id", f"{res['source_id']}[{res['start']}:{res['end']}]")
    lines = [
        f"finding : {head}",
        f"nguồn   : {res['path']}",
        f"vị trí  : char {res['start']}–{res['end']} ({res['length']} ký tự) "
        f"= dòng {res['line']}:{res['col']} → {res['end_line']}:{res['end_col']}",
    ]
    if res.get("verify_status"):
        flag = " (đã duyệt)" if res.get("reviewed") else " (chưa duyệt)"
        lines.append(f"trạng thái: {res['verify_status']}{flag}")
    if res["match"] is None:
        lines.append("bất biến: — (không có quote để đối chiếu)")
    elif res["match"]:
        lines.append("bất biến: ✅ text[start:end] == quote — khớp từng ký tự")
    else:
        lines.append("bất biến: ❌ VỠ — span không khớp quote")

    lines.append("")
    if context:
        lines.append("─" * 72)
        if res["before"]:
            lines.append("…" + res["before"])
        lines.append("▶▶▶" + res["resolved_text"] + "◀◀◀")
        if res["after"]:
            lines.append(res["after"] + "…")
        lines.append("─" * 72)
    else:
        lines.append("▶▶▶" + res["resolved_text"] + "◀◀◀")

    if res["match"] is False:
        lines += ["", f"quote ghi trong record: {res['quote']!r}"]
    if res.get("observation"):
        lines += ["", f"observation: {res['observation']}"]
    lines.append(f"\nmở trong Obsidian: {res['obsidian_uri']}")
    return "\n".join(lines)


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except AttributeError:
            pass

    ap = argparse.ArgumentParser(
        prog="ingest/resolve.py",
        description="Resolve finding -> đúng span ký tự trong file nguồn",
    )
    ap.add_argument("finding_id", nargs="?", help="id đầy đủ hoặc tiền tố >= 6 ký tự")
    ap.add_argument("--source", help="resolve trực tiếp theo source_id")
    ap.add_argument("--start", type=int)
    ap.add_argument("--end", type=int)
    ap.add_argument("--context", type=int, default=DEFAULT_CONTEXT, help="số ký tự ngữ cảnh 2 bên")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--check-all", action="store_true", help="audit mọi finding trong pack")
    args = ap.parse_args(argv)

    if args.check_all:
        stats = check_all()
        total = stats["total"]
        active = total - stats["superseded"]
        pct = f"{stats['ok'] / active * 100:.0f}%" if active else "—"
        print(f"Tổng record        : {total}")
        print(f"  còn hiệu lực     : {active}")
        print(f"  đã superseded    : {stats['superseded']}  (giữ làm vết audit, không tính độ phủ)")
        print(f"Resolve đúng ký tự : {stats['ok']}/{active}  ({pct})")
        print(f"Locator kiểu cũ    : {stats['legacy']}  (chưa có offset — KHÔNG truy vết được)")
        print(f"VỠ bất biến        : {len(stats['broken'])}")
        print(f"Lỗi resolve        : {len(stats['error'])}")
        for fid, sid, got, want in stats["broken"]:
            print(f"  ✗ {fid} @{sid}\n      cắt ra: {got!r}\n      quote : {want!r}")
        for fid, err in stats["error"]:
            print(f"  ✗ {fid}: {err}")

        broken = len(stats["broken"]) + len(stats["error"])
        print()
        if active == 0:
            print("KẾT LUẬN: chưa có record còn hiệu lực nào để kiểm.")
        elif broken:
            print(f"KẾT LUẬN: ❌ {broken} record VỠ bất biến — pack KHÔNG bán được ở trạng thái này.")
        elif stats["legacy"]:
            print(f"KẾT LUẬN: ⚠ mới {stats['ok']}/{active} finding truy vết được về đúng ký tự ({pct}).")
            print(f"          {stats['legacy']} record còn locator kiểu cũ — chạy `python ingest/run.py migrate`.")
        else:
            print(f"KẾT LUẬN: ✅ toàn bộ {active} finding còn hiệu lực truy vết được về đúng ký tự nguồn.")
        # chỉ pass khi phủ 100% record còn hiệu lực — cổng chất lượng của knowledge pack
        return 0 if active and stats["ok"] == active else 1

    try:
        if args.source is not None:
            if args.start is None or args.end is None:
                print("Cần --start và --end khi dùng --source", file=sys.stderr)
                return 2
            res = resolve_span(args.source, args.start, args.end, context=args.context)
        elif args.finding_id:
            res = resolve(args.finding_id, context=args.context)
        else:
            ap.print_help()
            return 2
    except (ResolveError, FileNotFoundError) as e:
        print(f"✗ {e}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(_render(res, args.context))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
