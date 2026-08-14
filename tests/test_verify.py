"""Unit test cho Stage 2 — chạy: python -m unittest discover -s tests -t .

Fixture được ghi bằng BYTE với BOM + CRLF để mô phỏng đúng môi trường Windows.
"""

import unittest
from pathlib import Path

from ingest.schema import (
    RATIO_ALTERED,
    RATIO_REJECT,
    InvariantError,
    canonical,
    clear_cache,
    load_canonical,
    make_record,
    validate_record,
)
from ingest.verify import verify_quote

FIXTURES = Path(__file__).parent / "fixtures"
DOC = FIXTURES / "crlf_bom.md"

P1 = (
    "Vault là hệ thống tri thức có bằng chứng; giá trị nằm ở độ tin cậy "
    "chứ không phải kích thước. Mọi finding phải truy vết được về đúng ký tự "
    "trong file nguồn, không có ngoại lệ."
)
P2 = "Nguyên tắc nền tảng: LLM đề xuất, còn code mới là bên phán quyết cuối cùng."
P3 = (
    "Trong 90 ngày đầu vận hành, 3 trên 5 agent thất bại vì thiếu bằng chứng "
    "truy vết được, theo số liệu nội bộ của nhóm."
)
DUP = "Câu này xuất hiện đúng hai lần trong tài liệu."

BODY = "\n\n".join([
    "# Tài liệu kiểm thử",
    "## Phần 1",
    P1,
    "## Phần 2",
    P2,
    "## Phần 3",
    P3,
    "## Phần 4",
    DUP,
    "## Phần 5",
    DUP,
    "",
])


def write_fixture() -> None:
    """Ghi file với BOM + CRLF — chứng minh fix encoding/line-ending."""
    FIXTURES.mkdir(parents=True, exist_ok=True)
    with open(DOC, "wb") as f:
        f.write(b"\xef\xbb\xbf")
        f.write(BODY.replace("\n", "\r\n").encode("utf-8"))
    clear_cache()


SID = "tests/fixtures/crlf_bom.md"


class TestCanonical(unittest.TestCase):
    def setUp(self):
        write_fixture()

    def test_bom_and_crlf_stripped(self):
        text = load_canonical(SID)
        self.assertFalse(text.startswith("﻿"), "BOM chưa bị strip")
        self.assertNotIn("\r", text, "CRLF chưa được normalize về LF")
        self.assertTrue(text.startswith("# Tài liệu kiểm thử"))

    def test_canonical_is_idempotent(self):
        text = load_canonical(SID)
        self.assertEqual(canonical(text), text)


class TestVerify(unittest.TestCase):
    def setUp(self):
        write_fixture()

    # 1. Quote đúng -> verified + offset đúng + bất biến
    def test_exact_quote_verified(self):
        res = verify_quote(SID, P1)
        self.assertEqual(res["verify_status"], "verified")
        self.assertEqual(res["fuzzy_ratio"], 1.0)
        loc = res["locator"]
        text = load_canonical(SID)
        self.assertEqual(text[loc["start"]:loc["end"]], P1)

    def test_quote_with_crlf_still_verified(self):
        """LLM trả quote kèm CRLF (copy từ Windows) vẫn phải khớp."""
        res = verify_quote(SID, P1.replace("\n", "\r\n"))
        self.assertEqual(res["verify_status"], "verified")

    def test_multiline_quote_verified(self):
        text = load_canonical(SID)
        multi = "## Phần 2\n\n" + P2
        self.assertIn(multi, text)
        res = verify_quote(SID, multi)
        self.assertEqual(res["verify_status"], "verified")
        loc = res["locator"]
        self.assertEqual(text[loc["start"]:loc["end"]], multi)

    # 2. Lệch whitespace -> altered, ratio >= 0.97
    def test_whitespace_drift_altered_high_ratio(self):
        drifted = P1.replace("bằng chứng;", "bằng  chứng;").replace(
            "kích thước.", "kích thước.\n"
        )
        res = verify_quote(SID, drifted)
        self.assertEqual(res["verify_status"], "altered")
        self.assertGreaterEqual(res["fuzzy_ratio"], RATIO_ALTERED)
        self.assertFalse(res["needs_review"])
        # locator phải trỏ đúng đoạn nguồn
        text = load_canonical(SID)
        loc = res["locator"]
        self.assertEqual(text[loc["start"]:loc["end"]], res["source_text"])
        self.assertIn("tri thức có bằng chứng", res["source_text"])

    # 3. Đổi vài chữ -> altered + review bắt buộc
    def test_word_drift_needs_review(self):
        drifted = P1.replace("độ tin cậy", "tốc độ xử lý").replace(
            "không có ngoại lệ", "không hề có ngoại lệ nào"
        )
        res = verify_quote(SID, drifted)
        self.assertEqual(res["verify_status"], "altered")
        self.assertGreaterEqual(res["fuzzy_ratio"], RATIO_REJECT)
        self.assertLess(res["fuzzy_ratio"], RATIO_ALTERED)
        self.assertTrue(res["needs_review"])

    # 4. Bịa -> rejected
    def test_fabricated_rejected(self):
        res = verify_quote(SID, "Theo nghiên cứu của MIT năm 2024, 87% agent thất bại vì thiếu memory.")
        self.assertEqual(res["verify_status"], "rejected")
        self.assertLess(res["fuzzy_ratio"], RATIO_REJECT)
        self.assertIsNone(res["locator"])

    def test_empty_quote_rejected(self):
        for bad in ("", "   ", "\n\n"):
            self.assertEqual(verify_quote(SID, bad)["verify_status"], "rejected")

    # 5. Xuất hiện 2 lần -> ambiguous
    def test_duplicate_quote_ambiguous(self):
        res = verify_quote(SID, DUP)
        self.assertEqual(res["verify_status"], "ambiguous")
        self.assertEqual(res["occurrences"], 2)
        text = load_canonical(SID)
        loc = res["locator"]
        self.assertEqual(text[loc["start"]:loc["end"]], DUP)

    # Guard ngữ nghĩa: ratio cao KHÔNG đủ để tin
    def test_digit_drift_forces_review_despite_high_ratio(self):
        """Đổi 90 -> 80 vẫn cho ratio > 0.97 nhưng phải bị ép review."""
        res = verify_quote(SID, P3.replace("90 ngày", "80 ngày"))
        self.assertEqual(res["verify_status"], "altered")
        self.assertGreaterEqual(res["fuzzy_ratio"], RATIO_ALTERED)
        self.assertTrue(res["needs_review"], "Số liệu lệch mà không ép review")
        self.assertIn("số liệu lệch so với nguồn", res["risk_flags"])

    def test_negation_drop_forces_review_despite_high_ratio(self):
        """Nuốt chữ 'không' đảo ngược nghĩa — ratio không bắt được."""
        res = verify_quote(SID, P1.replace("không có ngoại lệ", "có ngoại lệ"))
        self.assertEqual(res["verify_status"], "altered")
        self.assertGreaterEqual(res["fuzzy_ratio"], RATIO_ALTERED)
        self.assertTrue(res["needs_review"], "Phủ định lệch mà không ép review")
        self.assertIn("từ phủ định lệch so với nguồn", res["risk_flags"])

    def test_pure_whitespace_drift_has_no_risk_flag(self):
        res = verify_quote(SID, P1.replace("bằng chứng;", "bằng  chứng;"))
        self.assertEqual(res["risk_flags"], [])
        self.assertFalse(res["needs_review"])

    # Tất định
    def test_deterministic(self):
        drifted = P1.replace("độ tin cậy", "độ tin cẩn")
        a = verify_quote(SID, drifted)
        clear_cache()
        b = verify_quote(SID, drifted)
        self.assertEqual(a, b)


class TestValidateRecord(unittest.TestCase):
    def setUp(self):
        write_fixture()

    def _record(self, quote):
        return make_record(SID, quote, "obs", verify_quote(SID, quote), model="test")

    def test_verified_record_passes(self):
        rec = self._record(P1)
        self.assertIs(validate_record(rec), rec)

    def test_altered_record_passes_invariant_on_source_text(self):
        rec = self._record(P1.replace("bằng chứng;", "bằng  chứng;"))
        self.assertEqual(rec["verify_status"], "altered")
        validate_record(rec)
        self.assertNotEqual(rec["quote"], rec["source_text"])

    def test_rejected_record_blocked(self):
        rec = self._record("Câu hoàn toàn bịa đặt không có trong tài liệu này.")
        with self.assertRaises(ValueError):
            validate_record(rec)

    def test_tampered_offset_caught(self):
        rec = self._record(P1)
        rec["locator"]["start"] += 3
        with self.assertRaises(InvariantError):
            validate_record(rec)

    def test_offset_past_eof_caught(self):
        rec = self._record(P1)
        rec["locator"]["end"] = 10 ** 9
        with self.assertRaises(InvariantError):
            validate_record(rec)

    def test_tampered_quote_on_verified_breaks_invariant(self):
        rec = self._record(P1)
        rec["quote"] = P1 + " thêm chữ"
        with self.assertRaises(InvariantError):
            validate_record(rec)

    def test_id_must_match_quote(self):
        """id là sha1(quote|source_id) — sửa quote mà giữ id cũ phải bị bắt."""
        rec = self._record(P1.replace("bằng chứng;", "bằng  chứng;"))
        self.assertEqual(rec["verify_status"], "altered")
        rec["quote"] = rec["quote"] + " thêm chữ"
        with self.assertRaises(ValueError):
            validate_record(rec)


if __name__ == "__main__":
    unittest.main()
