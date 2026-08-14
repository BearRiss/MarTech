"""Stage 2 — Code-verify. Lõi tin cậy: LLM đề xuất, CODE phán quyết.

Chỉ stdlib (json/hashlib/re/difflib/pathlib) và tất định: cùng input ->
cùng output, không phụ thuộc thứ tự dict hay random.

Thứ tự phán quyết:
  1. Exact match trên text canonical
       1 lần  -> verified   (offset chính xác, bất biến siết chặt)
       >1 lần -> ambiguous  (không tự chọn hộ; LLM phải trả thêm ngữ cảnh)
  2. Fuzzy trên CỬA SỔ text cùng cỡ quote (KHÔNG so cả file với quote)
       ratio >= 0.97        -> altered
       0.80 <= ratio < 0.97 -> altered + needs_review
       ratio <  0.80        -> rejected
"""

import difflib
import re

from .schema import (
    RATIO_ALTERED,
    RATIO_REJECT,
    canonical,
    load_canonical,
)

_WS = re.compile(r"\s+")

# Ratio là proxy cho "lệch whitespace", KHÔNG bảo vệ được ngữ nghĩa: sửa 1 chữ
# trong quote dài vẫn cho ratio > 0.97. Hai loại sửa dưới đây đảo nghĩa mà ratio
# không bắt được -> ép review bắt buộc bất kể ratio.
_NUM = re.compile(r"\d+(?:[.,]\d+)*\s*%?")
_NEG = re.compile(
    r"\b(?:không|chẳng|chưa|đừng|khỏi|thiếu|no|not|never|without)\b",
    re.IGNORECASE,
)


def _risk_flags(quote: str, source_text: str) -> list:
    """Khác biệt đảo nghĩa giữa quote và nguồn mà fuzzy_ratio không phản ánh."""
    flags = []
    if _NUM.findall(quote) != _NUM.findall(source_text):
        flags.append("số liệu lệch so với nguồn")
    if len(_NEG.findall(quote)) != len(_NEG.findall(source_text)):
        flags.append("từ phủ định lệch so với nguồn")
    return flags

# Trần chi phí cho fallback quét trượt trên file lớn
_MAX_FALLBACK_CANDIDATES = 400
_MAX_HITS_PER_ANCHOR = 16


def _find_all(text: str, needle: str, limit: int = 0) -> list:
    """Mọi vị trí xuất hiện của needle (kể cả chồng lấn)."""
    out, start = [], 0
    while True:
        i = text.find(needle, start)
        if i < 0:
            return out
        out.append(i)
        if limit and len(out) >= limit:
            return out
        start = i + 1


def _squeeze(s: str):
    """Gộp mọi run whitespace thành 1 space.

    Trả (squeezed, index_map) với index_map[i] = offset gốc của squeezed[i].
    Dùng để bắt trường hợp lệch DUY NHẤT ở whitespace — kiểu sai phổ biến
    nhất khi LLM copy quote (nuốt xuống dòng, đổi \\n thành space).
    """
    out, imap = [], []
    i, n = 0, len(s)
    while i < n:
        ch = s[i]
        if ch.isspace():
            out.append(" ")
            imap.append(i)
            while i < n and s[i].isspace():
                i += 1
        else:
            out.append(ch)
            imap.append(i)
            i += 1
    return "".join(out), imap


def _squeezed_spans(text: str, quote: str) -> list:
    """Vị trí (start, end) trong text khớp quote sau khi chuẩn hoá whitespace."""
    sq_text, imap = _squeeze(text)
    sq_quote = _WS.sub(" ", quote).strip()
    if not sq_quote:
        return []
    spans = []
    for i in _find_all(sq_text, sq_quote, limit=_MAX_HITS_PER_ANCHOR):
        j = i + len(sq_quote) - 1
        spans.append((imap[i], imap[j] + 1))
    return spans


def _anchor_starts(text: str, quote: str) -> list:
    """Ứng viên start suy từ các mẩu đặc trưng của quote tìm exact trong text."""
    n = len(quote)
    frag_len = min(40, max(8, n // 4))
    offsets = sorted({0, n // 4, n // 2, (3 * n) // 4, max(0, n - frag_len)})
    cands = set()
    for off in offsets:
        frag = quote[off:off + frag_len]
        if len(frag.strip()) < 4:
            continue
        for i in _find_all(text, frag, limit=_MAX_HITS_PER_ANCHOR):
            cands.add(max(0, i - off))
    return sorted(cands)


def _sliding_starts(text: str, quote: str, matcher) -> list:
    """Fallback khi không có anchor nào: quét trượt + lọc thô bằng quick_ratio."""
    n = len(quote)
    step = max(1, n // 3)
    scored = []
    for s in range(0, max(1, len(text) - n + 1), step):
        matcher.set_seq1(text[s:s + n])
        scored.append((matcher.quick_ratio(), s))
    if not scored:
        return []
    scored.sort(key=lambda t: (-t[0], t[1]))
    return [s for _, s in scored[:min(len(scored), _MAX_FALLBACK_CANDIDATES // 10 or 1)]]


def _best_window(text: str, quote: str):
    """Tìm cửa sổ text khớp quote nhất. Trả (start, end, ratio) tất định."""
    n = len(quote)
    if n == 0 or not text:
        return None

    matcher = difflib.SequenceMatcher(None, "", quote, autojunk=False)

    def score(s: int, e: int) -> float:
        s = max(0, s)
        e = min(len(text), e)
        if e <= s:
            return 0.0
        matcher.set_seq1(text[s:e])
        return matcher.ratio()

    candidates = []
    # Ưu tiên 1: khớp sau khi chuẩn hoá whitespace -> gần như chắc chắn đúng chỗ
    ws_spans = _squeezed_spans(text, quote)
    for s, e in ws_spans:
        candidates.append((s, e))
    # Ưu tiên 2: anchor exact fragment
    for s in _anchor_starts(text, quote):
        candidates.append((s, s + n))
    # Ưu tiên 3: quét trượt
    if not candidates:
        for s in _sliding_starts(text, quote, matcher):
            candidates.append((s, s + n))
    if not candidates:
        return None

    best = None  # (ratio, start, end)
    seen = set()
    for s, e in candidates:
        key = (s, e)
        if key in seen:
            continue
        seen.add(key)
        r = score(s, e)
        if best is None or r > best[0]:
            best = (r, s, e)

    # Tinh chỉnh biên bằng coordinate descent (thô -> mịn), tất định
    r, s, e = best
    slack = min(80, max(8, n // 3))
    for step in (max(1, slack // 8), 1):
        for _ in range(2):
            for ds in range(-slack, slack + 1, step):
                cand_s = s + ds
                if cand_s < 0:
                    continue
                cr = score(cand_s, e)
                if cr > r:
                    r, s = cr, cand_s
            for de in range(-slack, slack + 1, step):
                cand_e = e + de
                if cand_e <= s or cand_e > len(text):
                    continue
                cr = score(s, cand_e)
                if cr > r:
                    r, e = cr, cand_e
        slack = max(4, slack // 4)

    return (s, e, r)


def verify_quote(source_id: str, raw_quote: str) -> dict:
    """Phán quyết một quote. Không bao giờ raise vì quote xấu — trả rejected."""
    quote = canonical(raw_quote)
    verdict = {
        "verify_status": "rejected",
        "fuzzy_ratio": 0.0,
        "locator": None,
        "source_text": None,
        "note": "",
    }

    if not quote.strip():
        verdict["note"] = "Quote rỗng"
        return verdict

    text = load_canonical(source_id)

    # --- 1. Exact -----------------------------------------------------------
    hits = _find_all(text, quote)
    if len(hits) == 1:
        s = hits[0]
        e = s + len(quote)
        return {
            "verify_status": "verified",
            "fuzzy_ratio": 1.0,
            "locator": {"source_id": source_id, "start": s, "end": e},
            "source_text": text[s:e],
            "note": "",
            "occurrences": 1,
        }
    if len(hits) > 1:
        s = hits[0]
        e = s + len(quote)
        return {
            "verify_status": "ambiguous",
            "fuzzy_ratio": 1.0,
            "locator": {"source_id": source_id, "start": s, "end": e},
            "source_text": text[s:e],
            "note": f"Quote xuất hiện {len(hits)} lần — cần thêm ngữ cảnh để định vị",
            "occurrences": len(hits),
            "all_starts": hits[:20],
        }

    # --- 2. Fuzzy trên cửa sổ ----------------------------------------------
    best = _best_window(text, quote)
    if best is None:
        verdict["note"] = "Không tìm được cửa sổ ứng viên nào"
        return verdict

    s, e, ratio = best
    ratio = round(ratio, 4)
    source_text = text[s:e]

    risk = _risk_flags(quote, source_text)

    if ratio >= RATIO_ALTERED:
        return {
            "verify_status": "altered",
            "fuzzy_ratio": ratio,
            "locator": {"source_id": source_id, "start": s, "end": e},
            "source_text": source_text,
            "note": "; ".join(risk) if risk else "Lệch whitespace/dấu câu so với nguồn",
            "needs_review": bool(risk),
            "risk_flags": risk,
        }
    if ratio >= RATIO_REJECT:
        note = f"ratio {ratio} trong vùng [{RATIO_REJECT}, {RATIO_ALTERED}) — REVIEW BẮT BUỘC"
        return {
            "verify_status": "altered",
            "fuzzy_ratio": ratio,
            "locator": {"source_id": source_id, "start": s, "end": e},
            "source_text": source_text,
            "note": "; ".join([note] + risk),
            "needs_review": True,
            "risk_flags": risk,
        }

    verdict["fuzzy_ratio"] = ratio
    verdict["note"] = f"ratio {ratio} < ngưỡng {RATIO_REJECT} — bịa hoặc chunk hỏng"
    return verdict
