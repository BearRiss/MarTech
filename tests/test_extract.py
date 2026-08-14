"""Test phần Stage 1 KHÔNG cần gọi LLM: chunking, parse output, normalize.

Chunking sai = quote bị cắt đôi = REJECT giả. Parse sai = mất findings.
Cả hai phải test được offline.
"""

import unittest

from ingest.extract import chunk_by_paragraph, parse_findings
from ingest.schema import load_canonical, load_sources_index, resolve_path


class TestChunking(unittest.TestCase):
    def test_never_splits_a_paragraph(self):
        paras = [f"Đoạn số {i}. " + "nội dung dài " * 20 for i in range(12)]
        text = "\n\n".join(paras)
        for chunk in chunk_by_paragraph(text):
            for para in chunk.split("\n\n"):
                self.assertIn(para, paras, f"Chunk chứa mảnh không phải đoạn nguyên: {para[:60]!r}")

    def test_every_paragraph_survives(self):
        paras = [f"Đoạn {i} với nội dung riêng biệt " + "x" * (50 + i * 30) for i in range(15)]
        text = "\n\n".join(paras)
        joined = "\n\n".join(chunk_by_paragraph(text))
        for para in paras:
            self.assertIn(para, joined, f"Mất đoạn: {para[:40]!r}")

    def test_heading_attaches_to_following_paragraph(self):
        text = "## Tiêu đề A\n\n" + "nội dung A " * 60 + "\n\n## Tiêu đề B\n\n" + "nội dung B " * 60
        chunks = chunk_by_paragraph(text)
        for chunk in chunks:
            self.assertFalse(
                chunk.strip().startswith("## ") and len(chunk.strip()) < 120,
                "Heading đứng một mình thành chunk",
            )
        self.assertTrue(any("Tiêu đề A" in c and "nội dung A" in c for c in chunks))

    def test_respects_max_chars_when_possible(self):
        paras = ["đoạn vừa " * 40 for _ in range(20)]
        for chunk in chunk_by_paragraph("\n\n".join(paras), max_chars=1200):
            # chunk chỉ được vượt trần khi bản thân 1 đoạn đã dài hơn trần
            if len(chunk.split("\n\n")) > 1:
                self.assertLessEqual(len(chunk), 1200 + 400)

    def test_real_article_chunks_are_substrings_of_source(self):
        """Chunk phải là text nguyên bản -> quote trích từ chunk khớp được file."""
        sids = [s for s in sorted(load_sources_index()) if _ok(s)][:3]
        if not sids:
            self.skipTest("Không có source resolve được")
        for sid in sids:
            text = load_canonical(sid)
            for chunk in chunk_by_paragraph(text):
                for para in chunk.split("\n\n"):
                    self.assertIn(para, text, f"{sid}: chunk biến dạng so với nguồn")

    def test_empty_and_tiny_input(self):
        self.assertEqual(chunk_by_paragraph(""), [])
        self.assertEqual(chunk_by_paragraph("\n\n   \n\n"), [])
        self.assertEqual(chunk_by_paragraph("một câu ngắn."), ["một câu ngắn."])


def _ok(sid: str) -> bool:
    try:
        resolve_path(sid)
        return True
    except FileNotFoundError:
        return False


class TestParseFindings(unittest.TestCase):
    def test_plain_json_array(self):
        out = parse_findings('[{"quote": "abc", "observation": "vì sao"}]')
        self.assertEqual(out, [{"quote": "abc", "observation": "vì sao"}])

    def test_fenced_json(self):
        out = parse_findings('```json\n[{"quote": "abc", "observation": "x"}]\n```')
        self.assertEqual(len(out), 1)

    def test_chatty_prefix_and_suffix(self):
        raw = 'Đây là kết quả:\n[{"quote": "abc", "observation": "x"}]\nHy vọng giúp được bạn.'
        self.assertEqual(len(parse_findings(raw)), 1)

    def test_object_wrapper(self):
        self.assertEqual(len(parse_findings('{"findings": [{"quote": "a", "observation": "b"}]}')), 1)

    def test_drops_items_without_quote(self):
        raw = '[{"observation": "không có quote"}, {"quote": "", "observation": "rỗng"}, {"quote": "ok"}]'
        out = parse_findings(raw)
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]["quote"], "ok")

    def test_garbage_returns_empty(self):
        for bad in ("", "xin lỗi tôi không thể", "[[[", None):
            self.assertEqual(parse_findings(bad), [])

    def test_never_trusts_model_locator(self):
        """Model trả offset -> phải bị bỏ, code mới là bên tính offset."""
        raw = '[{"quote": "abc", "observation": "x", "locator": {"start": 999, "end": 1002}, "start": 5}]'
        out = parse_findings(raw)
        self.assertEqual(set(out[0]), {"quote", "observation"})


if __name__ == "__main__":
    unittest.main()
