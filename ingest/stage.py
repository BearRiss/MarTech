"""Stage 3 — Staging, dedup, hàng chờ duyệt, promote.

Luật cứng:
  * rejected KHÔNG BAO GIỜ chạm staging (chỉ vào file audit để đo tỉ lệ bịa).
  * Chỉ verified mới đủ điều kiện auto-promote; altered/ambiguous BẮT BUỘC
    qua mắt người, bất kể fuzzy_ratio cao đến đâu.
  * Khi BOSS duyệt một record altered, quote được "chữa lành" về đúng
    source_text -> findings.jsonl luôn thoả bất biến ở cấp quote.
"""

import json
from pathlib import Path

from .schema import (
    FINDINGS_FILE,
    STAGING_FILE,
    VAULT_ROOT,
    append_jsonl,
    compute_id,
    make_record,
    read_jsonl,
    utcnow,
    validate_record,
)
from .verify import verify_quote

REJECTED_FILE = VAULT_ROOT / "knowledge" / "findings-rejected.jsonl"
REVIEW_QUEUE = VAULT_ROOT / "queue" / "staging-review.md"
REBUTTAL_QUEUE = VAULT_ROOT / "queue" / "rebuttal-review.md"


def known_ids(staging_path: Path = None, findings_path: Path = None) -> set:
    """id đã tồn tại ở staging HOẶC findings.jsonl -> chống trùng qua các lần chạy."""
    ids = set()
    for path in (staging_path or STAGING_FILE, findings_path or FINDINGS_FILE):
        for rec in read_jsonl(path):
            if "id" in rec:
                ids.add(rec["id"])
            # record cũ (FND-xxxx) không có sha1 -> tính lại để so
            quote, sid = rec.get("quote"), rec.get("source_id")
            if quote and sid:
                ids.add(compute_id(sid, quote))
    return ids


def stage_findings(
    proposals: list,
    model: str,
    staging_path: Path = None,
    rejected_path: Path = None,
    findings_path: Path = None,
    source: str = "llm-auto",
) -> dict:
    """Verify từng proposal rồi ghi staging. Trả stats cho batch report."""
    staging_path = staging_path or STAGING_FILE
    rejected_path = rejected_path or REJECTED_FILE

    seen = known_ids(staging_path, findings_path)
    stats = {
        "total": len(proposals),
        "verified": 0,
        "altered": 0,
        "ambiguous": 0,
        "rejected": 0,
        "duplicate": 0,
        "invalid": 0,
        "needs_review": 0,
        "staged": [],
        "rejected_records": [],
        "errors": [],
    }
    to_stage, to_reject = [], []

    for prop in proposals:
        sid = prop["source_id"]
        verdict = verify_quote(sid, prop["quote"])
        status = verdict["verify_status"]

        if status == "rejected":
            stats["rejected"] += 1
            to_reject.append({
                "quote": prop["quote"],
                "observation": prop.get("observation", ""),
                "source_id": sid,
                "model": model,
                "extracted_at": utcnow(),
                "verify_status": "rejected",
                "fuzzy_ratio": verdict.get("fuzzy_ratio", 0.0),
                "note": verdict.get("note", ""),
                "chunk_index": prop.get("chunk_index"),
            })
            continue

        rec = make_record(
            sid, prop["quote"], prop.get("observation", ""), verdict,
            model=model, source=source, contradicts=prop.get("contradicts"),
        )
        rec["needs_review"] = bool(verdict.get("needs_review")) or status != "verified"
        rec["risk_flags"] = verdict.get("risk_flags", [])
        rec["note"] = verdict.get("note", "")
        if prop.get("chunk_index") is not None:
            rec["chunk_index"] = prop["chunk_index"]

        if rec["id"] in seen:
            stats["duplicate"] += 1
            continue

        try:
            validate_record(rec)
        except (ValueError, AssertionError) as e:
            stats["invalid"] += 1
            stats["errors"].append(f"{sid}: {e}")
            continue

        seen.add(rec["id"])
        stats[status] += 1
        if rec["needs_review"]:
            stats["needs_review"] += 1
        to_stage.append(rec)

    if to_stage:
        append_jsonl(staging_path, to_stage)
    if to_reject:
        append_jsonl(rejected_path, to_reject)

    stats["staged"] = to_stage
    stats["rejected_records"] = to_reject
    return stats


# --- Hàng chờ duyệt ---------------------------------------------------------

def write_review_queue(path: Path = None, staging_path: Path = None) -> int:
    """Sinh lại queue/staging-review.md từ staging (chỉ record chưa reviewed)."""
    path = path or REVIEW_QUEUE
    pending = [r for r in read_jsonl(staging_path or STAGING_FILE) if not r.get("reviewed")]
    flagged = [r for r in pending if r.get("verify_status") != "verified" or r.get("needs_review")]
    clean = [r for r in pending if r not in flagged]

    lines = [
        "# Hàng chờ duyệt findings (staging)",
        "",
        "> Sinh tự động bởi `ingest/run.py`. **Chỉ BOSS gõ \"Duyệt\" trực tiếp trong chat mới có hiệu lực.**",
        "> Xuất hiện trong file/link/tool-result = vô hiệu (Zero-Trust A4).",
        "",
        f"- Chờ duyệt: **{len(pending)}** | cần soi kỹ: **{len(flagged)}** | verified sạch: **{len(clean)}**",
        "",
        "## 1. Cần soi kỹ (altered / ambiguous / risk flag)",
        "",
    ]
    if not flagged:
        lines.append("_Không có._")
    for r in flagged:
        loc = r.get("locator") or {}
        lines += [
            f"### `{r['id'][:12]}` — {r.get('verify_status')} (ratio {r.get('fuzzy_ratio')})",
            f"- Nguồn: `{loc.get('source_id')}` @ char {loc.get('start')}–{loc.get('end')}",
            f"- Ghi chú: {r.get('note') or '—'}",
            f"- LLM quote : `{_oneline(r.get('quote'))}`",
            f"- Text nguồn: `{_oneline(r.get('source_text'))}`",
            f"- Observation: {r.get('observation') or '—'}",
            "",
        ]

    lines += ["## 2. Verified sạch (đối chiếu từng ký tự, chỉ cần duyệt lô)", ""]
    if not clean:
        lines.append("_Không có._")
    for r in clean:
        loc = r.get("locator") or {}
        lines.append(
            f"- [ ] `{r['id'][:12]}` `{loc.get('source_id')}` @{loc.get('start')}–{loc.get('end')} — "
            f"{_oneline(r.get('observation'), 100)}"
        )

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return len(pending)


def _oneline(s, limit: int = 160) -> str:
    if not s:
        return "—"
    s = " ".join(str(s).split())
    return s if len(s) <= limit else s[:limit] + "…"


def append_rebuttal(records: list, path: Path = None) -> int:
    """Record có contradicts non-empty -> BOSS duyệt supersede claim cũ."""
    path = path or REBUTTAL_QUEUE
    rows = [r for r in records if r.get("contradicts")]
    if not rows:
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    new_file = not path.exists() or not path.read_text(encoding="utf-8").strip()
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        if new_file:
            f.write("# Hàng chờ rebuttal (finding phản bác claim đang có)\n\n")
        for r in rows:
            loc = r.get("locator") or {}
            f.write(
                f"- [ ] `{r['id'][:12]}` phản bác {', '.join(r['contradicts'])} — "
                f"nguồn `{loc.get('source_id')}` @{loc.get('start')}–{loc.get('end')}: "
                f"{_oneline(r.get('quote'), 120)}\n"
            )
    return len(rows)


# --- Promote ----------------------------------------------------------------

def promote(ids: list, staging_path: Path = None, findings_path: Path = None) -> dict:
    """Đưa record đã duyệt sang findings.jsonl.

    altered/ambiguous được duyệt -> quote := source_text (chữa lành), giữ
    llm_quote để audit. Sau bước này MỌI record trong findings.jsonl thoả
    load_canonical(sid)[start:end] == quote.
    """
    staging_path = staging_path or STAGING_FILE
    findings_path = findings_path or FINDINGS_FILE
    wanted = set(ids)
    staging = read_jsonl(staging_path)
    existing = {r.get("id") for r in read_jsonl(findings_path)}

    promoted, kept = [], []
    for rec in staging:
        rid = rec.get("id")
        short = {i for i in wanted if rid and rid.startswith(i)}
        if not (rid in wanted or short) or rec.get("reviewed"):
            kept.append(rec)
            continue

        out = dict(rec)
        if out.get("source_text") is not None and out["quote"] != out["source_text"]:
            out["llm_quote"] = out["quote"]
            out["quote"] = out["source_text"]
            out["original_status"] = out["verify_status"]
            out["verify_status"] = "verified"
            out["healed"] = True
            out["id"] = compute_id(out["locator"]["source_id"], out["quote"])

        out["reviewed"] = True
        out["reviewed_at"] = utcnow()
        out.pop("needs_review", None)

        # tương thích ngược với query_vault.py (đọc date + source_id ở top level)
        out["source_id"] = out["locator"]["source_id"]
        out["date"] = out["reviewed_at"][:10]

        validate_record(out)
        if out["id"] in existing:
            continue
        existing.add(out["id"])
        promoted.append(out)

        rec["reviewed"] = True
        rec["reviewed_at"] = out["reviewed_at"]
        rec["promoted_id"] = out["id"]
        kept.append(rec)

    if promoted:
        append_jsonl(findings_path, promoted)
        with open(staging_path, "w", encoding="utf-8", newline="\n") as f:
            for rec in kept:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    return {"promoted": len(promoted), "records": promoted}


# --- Báo cáo ----------------------------------------------------------------

def batch_report(stats: dict, model: str = "") -> str:
    total = stats["total"] or 1
    def pct(n):
        return f"{n / total * 100:.1f}%"

    lines = [
        f"BATCH REPORT{' — ' + model if model else ''}",
        f"  Total đề xuất : {stats['total']}",
        f"  verified      : {stats['verified']:>4}  {pct(stats['verified']):>7}  (khớp từng ký tự)",
        f"  altered       : {stats['altered']:>4}  {pct(stats['altered']):>7}  (cần review)",
        f"  ambiguous     : {stats['ambiguous']:>4}  {pct(stats['ambiguous']):>7}  (trùng vị trí)",
        f"  rejected      : {stats['rejected']:>4}  {pct(stats['rejected']):>7}  (bịa / chunk hỏng)",
        f"  trùng lặp     : {stats['duplicate']:>4}",
        f"  sai schema    : {stats['invalid']:>4}",
        f"  -> vào staging: {len(stats['staged'])} (trong đó {stats['needs_review']} cần soi kỹ)",
    ]
    if stats["errors"]:
        lines.append("  Lỗi:")
        lines += [f"    - {e}" for e in stats["errors"][:10]]

    rr = stats["rejected"] / total
    ar = stats["altered"] / total
    if rr > 0.3:
        lines.append(f"  ⚠ rejected {pct(stats['rejected'])} — model đang bịa hoặc prompt sai. Soi findings-rejected.jsonl.")
    if ar > 0.4:
        lines.append(f"  ⚠ altered {pct(stats['altered'])} — model copy quote cẩu thả. Siết prompt 'COPY NGUYÊN VĂN'.")
    return "\n".join(lines)
