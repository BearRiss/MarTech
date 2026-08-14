"""Stage 0 (normalize) + Stage 1 (LLM-extract).

LLM CHỈ được đề xuất {quote, observation}. Nó KHÔNG bao giờ được trả locator/
offset — offset do code tính ở Stage 2. Đây là ranh giới giữ cho hệ thống
không tự đầu độc.

Chunk theo ĐOẠN NGUYÊN (\\n\\n), không bao giờ cắt ngang câu -> quote bị cắt
đôi không còn là nguyên nhân gây REJECT giả.
"""

import json
import os
import re
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

from .schema import load_canonical, resolve_path

API_BASE = os.environ.get("HERMES_API_BASE", "http://187.127.218.93:20128/v1")
MODEL = os.environ.get("HERMES_MODEL", "Ana-Daily")
_API_KEY_VARS = ("HERMES_API_KEY", "ANA_API_KEY", "OPENAI_API_KEY")

MIN_CHUNK_CHARS = 400   # gộp đoạn ngắn cho đủ ngữ cảnh
MAX_CHUNK_CHARS = 4000  # trần an toàn cho context của model nhỏ
REQUEST_TIMEOUT = 180
MAX_RETRIES = 3


class ExtractError(RuntimeError):
    pass


def api_key() -> str:
    for var in _API_KEY_VARS:
        key = os.environ.get(var)
        if key:
            return key
    raise ExtractError(
        "Chưa có API key. Đặt biến môi trường HERMES_API_KEY (hoặc ANA_API_KEY) "
        "rồi chạy lại. KHÔNG hard-code key vào file."
    )


# --- Stage 0 — Normalize ----------------------------------------------------

class _TextExtractor(HTMLParser):
    _SKIP = {"script", "style", "head", "nav", "footer"}

    def __init__(self):
        super().__init__()
        self.parts = []
        self._skip_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in self._SKIP:
            self._skip_depth += 1
        elif tag in ("p", "div", "br", "li", "h1", "h2", "h3", "h4", "tr"):
            self.parts.append("\n\n")

    def handle_endtag(self, tag):
        if tag in self._SKIP and self._skip_depth:
            self._skip_depth -= 1

    def handle_data(self, data):
        if not self._skip_depth:
            self.parts.append(data)

    def text(self) -> str:
        raw = "".join(self.parts)
        raw = re.sub(r"[ \t]+", " ", raw)
        return re.sub(r"\n{3,}", "\n\n", raw).strip()


def ensure_markdown(source_id: str) -> Path:
    """Raw bất biến: .md dùng thẳng. .html -> sinh .md cạnh nó. .pdf -> từ chối rõ ràng."""
    path = resolve_path(source_id)
    suffix = path.suffix.lower()
    if suffix in (".md", ".markdown", ".txt"):
        return path
    if suffix in (".html", ".htm"):
        out = path.with_suffix(".md")
        if not out.exists():
            parser = _TextExtractor()
            parser.feed(path.read_text(encoding="utf-8", errors="replace"))
            out.write_text(parser.text(), encoding="utf-8", newline="\n")
        return out
    if suffix == ".pdf":
        raise ExtractError(
            f"{source_id}: nguồn PDF chưa có converter trong stdlib. "
            f"Chuyển tay sang .md đặt cạnh file rồi cập nhật path trong sources.jsonl."
        )
    raise ExtractError(f"{source_id}: không hỗ trợ định dạng {suffix!r}")


# --- Stage 1 — Chunk --------------------------------------------------------

_HEADING = re.compile(r"^#{1,6}\s+\S")


def chunk_by_paragraph(
    text: str,
    min_chars: int = MIN_CHUNK_CHARS,
    max_chars: int = MAX_CHUNK_CHARS,
) -> list:
    """Gộp các ĐOẠN NGUYÊN thành chunk. Không bao giờ cắt giữa đoạn.

    Heading được gắn vào chunk kế tiếp làm ngữ cảnh, không đứng một mình.
    """
    paras = [p for p in (p.strip("\n") for p in text.split("\n\n")) if p.strip()]
    chunks, cur, pending_heading = [], [], None

    for para in paras:
        if _HEADING.match(para.strip()) and len(para) < 120:
            pending_heading = para
            continue
        if pending_heading:
            para = pending_heading + "\n\n" + para
            pending_heading = None

        cur_len = sum(len(p) + 2 for p in cur)
        if cur and cur_len + len(para) > max_chars:
            chunks.append("\n\n".join(cur))
            cur = [para]
            continue
        cur.append(para)
        if sum(len(p) + 2 for p in cur) >= min_chars:
            chunks.append("\n\n".join(cur))
            cur = []

    if cur:
        chunks.append("\n\n".join(cur))
    return chunks


# --- Stage 1 — Gọi LLM ------------------------------------------------------

PROMPT = """Bạn là Evidence Extractor cho một vault tri thức có bằng chứng.

Nhiệm vụ: đọc đoạn văn bản dưới đây và trích ra tối đa {max_findings} phát hiện đáng giá.

QUY TẮC BẮT BUỘC:
1. "quote" phải COPY NGUYÊN VĂN TỪNG KÝ TỰ từ văn bản nguồn. Không sửa chính tả,
   không đổi dấu câu, không rút gọn, không thêm "...". Code sẽ đối chiếu từng ký
   tự với file gốc; sai một ký tự là bị loại.
2. Chỉ trích câu/cụm THỰC SỰ có trong văn bản. Nếu đoạn này không có gì đáng giá,
   trả về mảng rỗng [].
3. "observation" là nhận định NGẮN của bạn về việc vì sao quote đó đáng chú ý.
   Đây là chỗ duy nhất bạn được viết bằng lời của mình.
4. TUYỆT ĐỐI không trả về số dòng, offset hay vị trí. Code tự tính.

Chỉ in ra JSON array, không giải thích gì thêm:
[{{"quote": "...", "observation": "..."}}]

VĂN BẢN NGUỒN:
---
{chunk}
---
JSON:"""


def auth_headers(key: str) -> dict:
    """9Router xác thực bằng `X-API-Key` (router/main.py mục 4.2), còn gateway
    OpenAI-compatible dùng `Authorization: Bearer`. Gửi cả hai — vô hại, và
    tránh 401 khó hiểu khi không rõ đầu kia là loại nào."""
    return {
        "Content-Type": "application/json",
        "X-API-Key": key,
        "Authorization": f"Bearer {key}",
    }


def _post(payload: dict, key: str) -> dict:
    req = urllib.request.Request(
        f"{API_BASE}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers=auth_headers(key),
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:
        return json.loads(resp.read().decode("utf-8"))


def ping(timeout: int = 20) -> dict:
    """Thử endpoint + key. Trả {ok, detail, models}. Không ném lỗi."""
    try:
        key = api_key()
    except ExtractError as e:
        return {"ok": False, "detail": str(e), "models": []}

    req = urllib.request.Request(f"{API_BASE}/models", headers=auth_headers(key))
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        models = [m.get("id") for m in data.get("data", []) if isinstance(m, dict)]
        return {"ok": True, "detail": f"{API_BASE} trả về {len(models)} model", "models": models}
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")[:200]
        hint = {
            401: "key sai hoặc header không khớp (9Router cần X-API-Key)",
            403: "key đúng nhưng không đủ quyền",
            404: f"{API_BASE}/models không tồn tại — có thể endpoint là /route chứ không phải /v1",
        }.get(e.code, "")
        return {"ok": False, "detail": f"HTTP {e.code} — {hint}\n  {body}", "models": []}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "detail": f"{type(e).__name__}: {e}", "models": []}


def call_llm(prompt: str, model: str = None, temperature: float = 0.0) -> str:
    key = api_key()
    payload = {
        "model": model or MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": temperature,
        "stream": False,
    }
    last = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            data = _post(payload, key)
            return data["choices"][0]["message"]["content"]
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")[:300]
            last = f"HTTP {e.code}: {body}"
            if e.code in (401, 403, 404):
                raise ExtractError(f"{last}\n(kiểm tra HERMES_API_KEY / HERMES_MODEL)") from e
        except Exception as e:  # noqa: BLE001 — mạng/timeout/JSON đều retry được
            last = f"{type(e).__name__}: {e}"
        if attempt < MAX_RETRIES:
            time.sleep(2 ** attempt)
    raise ExtractError(f"Gọi LLM thất bại sau {MAX_RETRIES} lần — {last}")


_FENCE = re.compile(r"```(?:json)?\s*(.*?)```", re.DOTALL)


def parse_findings(raw: str) -> list:
    """Bóc JSON array từ output của model, chịu được ```fence``` và văn thừa."""
    if not raw:
        return []
    text = raw.strip()
    m = _FENCE.search(text)
    if m:
        text = m.group(1).strip()

    candidates = [text]
    i, j = text.find("["), text.rfind("]")
    if i >= 0 and j > i:
        candidates.append(text[i:j + 1])

    for cand in candidates:
        try:
            data = json.loads(cand)
        except json.JSONDecodeError:
            continue
        if isinstance(data, dict):
            data = data.get("findings") or data.get("results") or [data]
        if not isinstance(data, list):
            continue
        out = []
        for item in data:
            if not isinstance(item, dict):
                continue
            quote = item.get("quote")
            if isinstance(quote, str) and quote.strip():
                out.append({
                    "quote": quote,
                    "observation": str(item.get("observation", "")).strip(),
                })
        return out
    return []


def extract_from_source(
    source_id: str,
    limit_chunks: int = 0,
    max_findings: int = 3,
    on_chunk=None,
) -> list:
    """Trả list {source_id, quote, observation, chunk_index}. Chưa verify."""
    ensure_markdown(source_id)
    text = load_canonical(source_id)
    chunks = chunk_by_paragraph(text)
    if limit_chunks:
        chunks = chunks[:limit_chunks]

    proposals = []
    for idx, chunk in enumerate(chunks):
        raw = call_llm(PROMPT.format(chunk=chunk, max_findings=max_findings))
        items = parse_findings(raw)
        for item in items[:max_findings]:
            proposals.append({
                "source_id": source_id,
                "quote": item["quote"],
                "observation": item["observation"],
                "chunk_index": idx,
            })
        if on_chunk:
            on_chunk(idx, len(chunks), len(items))
    return proposals
