"""Schema + canonical text layer — cột sống độ tin cậy của vault.

LUẬT CỨNG (mọi consumer phải tuân, kể cả UI sản phẩm "click-to-source"):

    load_canonical(source_id)[start:end] == source_text

Offset LUÔN tính trên text đã canonical-hoá (BOM stripped, CRLF -> LF),
KHÔNG phải trên byte gốc trên đĩa. Bất kỳ ai resolve locator phải
canonical-hoá y hệt trước khi cắt chuỗi.

Với record verify_status == "verified" thì source_text == quote, nên
bất biến rút gọn thành load_canonical(sid)[start:end] == quote.
"""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

# --- Ngưỡng cứng (ghi trong .hermes.md, không hard-code rải rác) -------------
RATIO_ALTERED = 0.97  # >= : lệch whitespace/dấu câu  -> altered
RATIO_REJECT = 0.80   # <  : bịa hoặc chunk hỏng      -> rejected

VERIFY_STATUSES = ("verified", "altered", "ambiguous", "rejected")
STAGEABLE_STATUSES = ("verified", "altered", "ambiguous")  # rejected KHÔNG vào staging

VAULT_ROOT = Path(__file__).parent.parent.resolve()
SOURCES_JSONL = VAULT_ROOT / "knowledge" / "sources.jsonl"
STAGING_FILE = VAULT_ROOT / "knowledge" / "findings-staging.jsonl"
FINDINGS_FILE = VAULT_ROOT / "knowledge" / "findings.jsonl"


class InvariantError(AssertionError):
    """Bất biến canonical bị vi phạm — record TUYỆT ĐỐI không được vào staging."""


# --- Sources index ----------------------------------------------------------

def load_sources_index() -> dict:
    """Đọc sources.jsonl -> {source_id: path (relative to vault root)}."""
    index = {}
    if not SOURCES_JSONL.exists():
        return index
    with open(SOURCES_JSONL, encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                d = json.loads(line)
            except json.JSONDecodeError as e:
                raise ValueError(f"sources.jsonl dòng {lineno} hỏng JSON: {e}") from e
            if "id" in d and "path" in d:
                index[d["id"]] = d["path"]
    return index


def resolve_path(source_id: str) -> Path:
    """source_id -> Path thực tế. Tra sources.jsonl trước (tên file tiếng Việt).

    KHÔNG fallback mò thư mục khác: nếu path khai trong index sai, ta muốn
    fail lớn tiếng chứ không âm thầm verify nhầm file. Dùng `run.py --doctor`
    để liệt kê source không resolve được.
    """
    index = load_sources_index()
    if source_id in index:
        p = (VAULT_ROOT / index[source_id]).resolve()
        if p.exists():
            return p
        raise FileNotFoundError(
            f"{source_id}: sources.jsonl khai path '{index[source_id]}' nhưng file không tồn tại"
        )
    # source_id có thể là đường dẫn trực tiếp (dùng trong test / ad-hoc)
    p = (VAULT_ROOT / source_id).resolve()
    if p.exists():
        return p
    p = Path(source_id)
    if p.is_absolute() and p.exists():
        return p
    raise FileNotFoundError(f"Không tìm thấy file nguồn cho source_id: {source_id}")


# --- Canonical text ---------------------------------------------------------

def canonical(text: str) -> str:
    """Chuẩn hoá DUY NHẤT: strip BOM + CRLF/CR -> LF. Dùng ở MỌI nơi."""
    if not text:
        return ""
    text = text.lstrip("﻿")
    return text.replace("\r\n", "\n").replace("\r", "\n")


_cache: dict = {}  # source_id -> (mtime_ns, size, text)


def load_canonical(source_id: str, use_cache: bool = True) -> str:
    """Đọc file nguồn UTF-8 tường minh -> text canonical. Cache theo mtime."""
    path = resolve_path(source_id)
    st = path.stat()
    key = str(path)
    if use_cache:
        hit = _cache.get(key)
        if hit and hit[0] == st.st_mtime_ns and hit[1] == st.st_size:
            return hit[2]
    text = canonical(path.read_text(encoding="utf-8"))
    if use_cache:
        _cache[key] = (st.st_mtime_ns, st.st_size, text)
    return text


def clear_cache() -> None:
    _cache.clear()


# --- Record -----------------------------------------------------------------

def compute_id(source_id: str, quote: str) -> str:
    """id tất định = sha1(quote_canonical|source_id). Idempotent qua các lần chạy."""
    return hashlib.sha1(f"{canonical(quote)}|{source_id}".encode("utf-8")).hexdigest()


def utcnow() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def make_record(
    source_id: str,
    quote: str,
    observation: str,
    verdict: dict,
    model: str,
    source: str = "llm-auto",
    contradicts=None,
) -> dict:
    """Ghép kết quả verify thành record đúng schema. Không validate ở đây."""
    quote = canonical(quote)
    return {
        "id": compute_id(source_id, quote),
        "quote": quote,
        "observation": observation,
        "locator": verdict.get("locator"),
        "source_text": verdict.get("source_text"),
        "source": source,
        "model": model,
        "extracted_at": utcnow(),
        "verify_status": verdict["verify_status"],
        "fuzzy_ratio": verdict.get("fuzzy_ratio", 0.0),
        "contradicts": list(contradicts or []),
        "reviewed": False,
        "reviewed_at": None,
    }


def validate_record(record: dict) -> dict:
    """Cổng cuối trước staging. Raise nếu sai schema hoặc vi phạm bất biến."""
    for field in ("id", "quote", "locator", "verify_status", "source_text"):
        if field not in record:
            raise ValueError(f"Record thiếu field bắt buộc: {field}")

    status = record["verify_status"]
    if status not in VERIFY_STATUSES:
        raise ValueError(f"verify_status không hợp lệ: {status!r}")
    if status == "rejected":
        raise ValueError("Record rejected không được đưa vào staging")

    loc = record["locator"]
    if not isinstance(loc, dict) or not {"source_id", "start", "end"} <= set(loc):
        raise ValueError(f"locator sai định dạng: {loc!r}")

    sid, start, end = loc["source_id"], loc["start"], loc["end"]
    if not isinstance(start, int) or not isinstance(end, int) or start < 0 or end < start:
        raise ValueError(f"offset không hợp lệ: start={start!r} end={end!r}")

    text = load_canonical(sid)
    if end > len(text):
        raise InvariantError(f"{record['id']}: end={end} vượt độ dài nguồn {len(text)}")

    # BẤT BIẾN CANONICAL — áp cho MỌI status vào staging
    if text[start:end] != record["source_text"]:
        raise InvariantError(
            f"{record['id']}: text[{start}:{end}] != source_text "
            f"({text[start:end]!r} vs {record['source_text']!r})"
        )

    # verified nghĩa là quote khớp tuyệt đối với nguồn
    if status == "verified" and text[start:end] != record["quote"]:
        raise InvariantError(f"{record['id']}: status=verified nhưng text[start:end] != quote")

    if record["id"] != compute_id(sid, record["quote"]):
        raise ValueError(f"{record['id']}: id không khớp sha1(quote|source_id)")

    return record


def read_jsonl(path: Path) -> list:
    if not Path(path).exists():
        return []
    out = []
    with open(path, encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise ValueError(f"{path} dòng {lineno} hỏng JSON: {e}") from e
    return out


def append_jsonl(path: Path, records: list) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
