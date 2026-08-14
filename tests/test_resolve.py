"""Test resolver click-to-source.

Resolver là thứ người mua pack cầm để tự kiểm chứng. Nó phải:
  - cắt đúng span trên text CANONICAL (không phải byte thô)
  - nói THẬT khi span không khớp quote (không được im lặng bỏ qua)
"""

import tempfile
import unittest
from pathlib import Path

from ingest.resolve import (
    ResolveError,
    line_col,
    obsidian_uri,
    resolve_span,
)
from ingest.schema import load_canonical, resolve_path
from ingest.verify import verify_quote
from tests.test_verify import P1, P2, SID, write_fixture


class TestLineCol(unittest.TestCase):
    def test_first_char(self):
        self.assertEqual(line_col("abc\ndef", 0), (1, 1))

    def test_after_newline(self):
        self.assertEqual(line_col("abc\ndef", 4), (2, 1))

    def test_mid_line(self):
        self.assertEqual(line_col("abc\ndef", 6), (2, 3))

    def test_matches_manual_count(self):
        text = "một\n\nhai\nba\n\nbốn"
        idx = text.index("ba")
        line, col = line_col(text, idx)
        self.assertEqual(text.split("\n")[line - 1][col - 1:col + 1], "ba")


class TestResolveSpan(unittest.TestCase):
    def setUp(self):
        write_fixture()

    def test_roundtrip_verify_then_resolve(self):
        """verify tìm offset -> resolve cắt lại đúng y quote. Vòng tròn khép kín."""
        for quote in (P1, P2):
            v = verify_quote(SID, quote)
            self.assertEqual(v["verify_status"], "verified")
            loc = v["locator"]
            res = resolve_span(SID, loc["start"], loc["end"], quote=quote)
            self.assertTrue(res["match"])
            self.assertEqual(res["resolved_text"], quote)

    def test_reports_mismatch_instead_of_hiding_it(self):
        v = verify_quote(SID, P1)
        loc = v["locator"]
        res = resolve_span(SID, loc["start"] + 5, loc["end"], quote=P1)
        self.assertFalse(res["match"], "Resolver im lặng khi span lệch")

    def test_context_surrounds_span(self):
        v = verify_quote(SID, P2)
        loc = v["locator"]
        res = resolve_span(SID, loc["start"], loc["end"], quote=P2, context=50)
        text = load_canonical(SID)
        self.assertEqual(res["before"], text[max(0, loc["start"] - 50):loc["start"]])
        self.assertEqual(res["after"], text[loc["end"]:loc["end"] + 50])
        self.assertTrue(res["before"] + res["resolved_text"] + res["after"] in text)

    def test_line_col_points_at_quote(self):
        v = verify_quote(SID, P2)
        loc = v["locator"]
        res = resolve_span(SID, loc["start"], loc["end"], quote=P2)
        line = load_canonical(SID).split("\n")[res["line"] - 1]
        self.assertTrue(line[res["col"] - 1:].startswith(P2[:20]))

    def test_out_of_range_rejected(self):
        with self.assertRaises(ResolveError):
            resolve_span(SID, 0, 10 ** 9)
        with self.assertRaises(ResolveError):
            resolve_span(SID, -5, 10)
        with self.assertRaises(ResolveError):
            resolve_span(SID, 100, 50)

    def test_crlf_file_offsets_are_canonical_not_raw_bytes(self):
        """Cắt trên byte thô của file CRLF sẽ lệch — đây là bẫy chính trên Windows."""
        v = verify_quote(SID, P2)
        loc = v["locator"]
        res = resolve_span(SID, loc["start"], loc["end"], quote=P2)
        self.assertTrue(res["match"])
        with open(resolve_path(SID), encoding="utf-8-sig", newline="") as f:
            raw = f.read()
        self.assertIn("\r\n", raw, "Fixture phải là CRLF thì test này mới có nghĩa")
        # cùng offset áp lên text thô -> KHÔNG khớp, chứng minh phải canonical hoá
        self.assertNotEqual(raw[loc["start"]:loc["end"]], P2)

    def test_obsidian_uri_escapes_spaces(self):
        uri = obsidian_uri(Path("raw/articles/Tên có dấu cách.md"))
        self.assertTrue(uri.startswith("obsidian://open?vault="))
        self.assertNotIn(" ", uri)


class TestCheckAll(unittest.TestCase):
    def test_check_all_flags_broken_offsets(self):
        """check_all phải đếm được record vỡ, không báo bừa là sạch."""
        import ingest.resolve as R

        write_fixture()
        v = verify_quote(SID, P1)
        good = {"id": "a" * 40, "quote": P1, "locator": v["locator"]}
        bad_loc = dict(v["locator"])
        bad_loc["start"] += 7
        bad = {"id": "b" * 40, "quote": P1, "locator": bad_loc}
        legacy = {"id": "FND-0001", "quote": P1, "locator": "raw/x.md#L5"}

        original = R._all_records
        R._all_records = lambda: [good, bad, legacy]
        try:
            stats = R.check_all()
        finally:
            R._all_records = original

        self.assertEqual(stats["total"], 3)
        self.assertEqual(stats["ok"], 1)
        self.assertEqual(stats["legacy"], 1)
        self.assertEqual(len(stats["broken"]), 1)
        self.assertEqual(stats["broken"][0][0], "b" * 40)

    def test_cli_never_claims_success_without_full_coverage(self):
        """Bug đã sửa: 0/13 resolve được mà vẫn in '✅ MỌI finding truy vết được'."""
        import io
        from contextlib import redirect_stdout

        import ingest.resolve as R

        write_fixture()
        v = verify_quote(SID, P1)
        good = {"id": "a" * 40, "quote": P1, "locator": v["locator"]}
        legacy = {"id": "FND-0001", "quote": P1, "locator": "raw/x.md#L5"}
        bad_loc = dict(v["locator"])
        bad_loc["start"] += 7
        bad = {"id": "b" * 40, "quote": P1, "locator": bad_loc}

        original = R._all_records
        try:
            superseded = {"id": "c" * 40, "quote": P1, "locator": "raw/x.md#L9",
                          "status": "superseded", "superseded_by": ["d" * 40]}
            for name, records, want_code, forbidden in [
                ("chỉ legacy", [legacy], 1, "✅"),
                ("có record vỡ", [good, bad], 1, "✅"),
                ("phủ 100%", [good], 0, "❌"),
                # record đã retire không được kéo tụt độ phủ
                ("có superseded", [good, superseded], 0, "❌"),
                # nhưng superseded KHÔNG được che lấp record thật sự vỡ
                ("superseded + vỡ", [good, bad, superseded], 1, "✅"),
            ]:
                R._all_records = lambda recs=records: recs
                buf = io.StringIO()
                with redirect_stdout(buf):
                    code = R.main(["--check-all"])
                out = buf.getvalue()
                self.assertEqual(code, want_code, f"{name}: exit code sai\n{out}")
                self.assertNotIn(forbidden, out, f"{name}: kết luận sai\n{out}")
        finally:
            R._all_records = original


if __name__ == "__main__":
    unittest.main()
