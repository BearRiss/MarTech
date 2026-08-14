"""Test Stage 3: staging, dedup, chữa lành khi promote, hàng chờ duyệt.

Toàn bộ chạy trên file tạm — KHÔNG đụng knowledge/findings.jsonl thật.
"""

import shutil
import tempfile
import unittest
from pathlib import Path

from ingest.schema import load_canonical, read_jsonl
from ingest.stage import batch_report, promote, stage_findings, write_review_queue
from tests.test_verify import DUP, P1, P3, SID, write_fixture


class TestStage(unittest.TestCase):
    def setUp(self):
        write_fixture()
        self.tmp = Path(tempfile.mkdtemp(prefix="stage_test_"))
        self.staging = self.tmp / "staging.jsonl"
        self.rejected = self.tmp / "rejected.jsonl"
        self.findings = self.tmp / "findings.jsonl"

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _stage(self, proposals):
        return stage_findings(
            proposals, model="test-model",
            staging_path=self.staging, rejected_path=self.rejected,
            findings_path=self.findings,  # cách ly hoàn toàn khỏi vault thật
        )

    def test_rejected_never_reaches_staging(self):
        stats = self._stage([
            {"source_id": SID, "quote": P1, "observation": "thật"},
            {"source_id": SID, "quote": "Hoàn toàn bịa đặt, không có trong tài liệu.", "observation": "bịa"},
        ])
        self.assertEqual(stats["verified"], 1)
        self.assertEqual(stats["rejected"], 1)
        staged = read_jsonl(self.staging)
        self.assertEqual(len(staged), 1)
        self.assertTrue(all(r["verify_status"] != "rejected" for r in staged))
        # nhưng vẫn được lưu để đo tỉ lệ bịa của model
        self.assertEqual(len(read_jsonl(self.rejected)), 1)

    def test_dedup_across_runs(self):
        prop = [{"source_id": SID, "quote": P1, "observation": "x"}]
        self._stage(prop)
        stats = self._stage(prop)
        self.assertEqual(stats["duplicate"], 1)
        self.assertEqual(len(read_jsonl(self.staging)), 1)

    def test_altered_flagged_for_review(self):
        stats = self._stage([
            {"source_id": SID, "quote": P1.replace("bằng chứng;", "bằng  chứng;"), "observation": "x"},
        ])
        self.assertEqual(stats["altered"], 1)
        self.assertEqual(stats["needs_review"], 1)
        self.assertTrue(read_jsonl(self.staging)[0]["needs_review"])

    def test_ambiguous_flagged(self):
        stats = self._stage([{"source_id": SID, "quote": DUP, "observation": "x"}])
        self.assertEqual(stats["ambiguous"], 1)
        self.assertTrue(read_jsonl(self.staging)[0]["needs_review"])

    def test_promote_verified_keeps_quote(self):
        self._stage([{"source_id": SID, "quote": P1, "observation": "x"}])
        rid = read_jsonl(self.staging)[0]["id"]
        res = promote([rid], staging_path=self.staging, findings_path=self.findings)
        self.assertEqual(res["promoted"], 1)
        rec = read_jsonl(self.findings)[0]
        self.assertEqual(rec["quote"], P1)
        self.assertTrue(rec["reviewed"])
        self.assertFalse(rec.get("healed"))
        # tương thích ngược cho query_vault.py
        self.assertEqual(rec["source_id"], SID)
        self.assertIn("date", rec)

    def test_promote_altered_heals_quote_to_source(self):
        drifted = P1.replace("bằng chứng;", "bằng  chứng;")
        self._stage([{"source_id": SID, "quote": drifted, "observation": "x"}])
        rid = read_jsonl(self.staging)[0]["id"]
        res = promote([rid], staging_path=self.staging, findings_path=self.findings)
        rec = res["records"][0]
        self.assertTrue(rec["healed"])
        self.assertEqual(rec["llm_quote"], drifted)
        self.assertEqual(rec["original_status"], "altered")
        self.assertEqual(rec["verify_status"], "verified")
        # BẤT BIẾN cấp quote sau khi chữa lành
        text = load_canonical(SID)
        loc = rec["locator"]
        self.assertEqual(text[loc["start"]:loc["end"]], rec["quote"])

    def test_every_promoted_record_satisfies_invariant(self):
        self._stage([
            {"source_id": SID, "quote": P1, "observation": "a"},
            {"source_id": SID, "quote": P3.replace(" ", "  ", 1), "observation": "b"},
            {"source_id": SID, "quote": DUP, "observation": "c"},
        ])
        ids = [r["id"] for r in read_jsonl(self.staging)]
        promote(ids, staging_path=self.staging, findings_path=self.findings)
        recs = read_jsonl(self.findings)
        self.assertEqual(len(recs), 3)
        for rec in recs:
            text = load_canonical(rec["locator"]["source_id"])
            loc = rec["locator"]
            self.assertEqual(text[loc["start"]:loc["end"]], rec["quote"], rec["id"])

    def test_promote_marks_staging_reviewed_and_is_idempotent(self):
        self._stage([{"source_id": SID, "quote": P1, "observation": "x"}])
        rid = read_jsonl(self.staging)[0]["id"]
        promote([rid], staging_path=self.staging, findings_path=self.findings)
        again = promote([rid], staging_path=self.staging, findings_path=self.findings)
        self.assertEqual(again["promoted"], 0)
        self.assertEqual(len(read_jsonl(self.findings)), 1)
        self.assertTrue(read_jsonl(self.staging)[0]["reviewed"])

    def test_review_queue_separates_flagged_from_clean(self):
        self._stage([
            {"source_id": SID, "quote": P1, "observation": "sạch"},
            {"source_id": SID, "quote": P3.replace("90 ngày", "80 ngày"), "observation": "lệch số"},
        ])
        out = self.tmp / "review.md"
        pending = write_review_queue(path=out, staging_path=self.staging)
        self.assertEqual(pending, 2)
        body = out.read_text(encoding="utf-8")
        self.assertIn("Cần soi kỹ", body)
        self.assertIn("số liệu lệch", body)
        self.assertIn("Verified sạch", body)

    def test_batch_report_shape(self):
        stats = self._stage([
            {"source_id": SID, "quote": P1, "observation": "a"},
            {"source_id": SID, "quote": "Bịa hoàn toàn không hề có trong tài liệu.", "observation": "b"},
        ])
        report = batch_report(stats, model="test-model")
        self.assertIn("verified", report)
        self.assertIn("rejected", report)
        self.assertIn("50.0%", report)


if __name__ == "__main__":
    unittest.main()
