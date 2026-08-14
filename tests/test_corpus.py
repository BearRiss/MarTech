"""Chạy verify trên file raw THẬT — chứng minh bất biến giữ 100%.

Đây là test bắt được lỗi chí tử của bản cũ: fuzzy so cả file với quote nên
ratio ~ 2*len(quote)/len(text) ~ 0.01 -> mọi quote lệch 1 dấu cách đều bị
rejected. Trên fixture 30 ký tự thì không lộ; trên bài 8-200 KB thì lộ ngay.
"""

import time
import unittest

from ingest.schema import (
    RATIO_ALTERED,
    RATIO_REJECT,
    load_canonical,
    load_sources_index,
    make_record,
    resolve_path,
    validate_record,
)
from ingest.verify import verify_quote

MIN_LEN = 80
MAX_LEN = 600
SAMPLES_PER_SOURCE = 4


def resolvable_sources() -> list:
    out = []
    for sid in sorted(load_sources_index()):
        try:
            resolve_path(sid)
        except FileNotFoundError:
            continue
        out.append(sid)
    return out


def sample_paragraphs(text: str, n: int = SAMPLES_PER_SOURCE) -> list:
    """Chọn đoạn tất định: đoạn đủ dài, trải đều tài liệu, xuất hiện đúng 1 lần."""
    paras = [p.strip() for p in text.split("\n\n")]
    good = [p for p in paras if MIN_LEN <= len(p) <= MAX_LEN and text.count(p) == 1]
    if not good:
        return []
    if len(good) <= n:
        return good
    step = len(good) / n
    return [good[int(i * step)] for i in range(n)]


SOURCES = resolvable_sources()


@unittest.skipIf(not SOURCES, "Không có source nào resolve được")
class TestRealCorpus(unittest.TestCase):
    def test_exact_quotes_all_verified(self):
        checked = 0
        for sid in SOURCES:
            text = load_canonical(sid)
            for para in sample_paragraphs(text):
                res = verify_quote(sid, para)
                self.assertEqual(
                    res["verify_status"], "verified",
                    f"{sid}: quote nguyên văn mà không verified — {para[:60]!r}",
                )
                loc = res["locator"]
                self.assertEqual(text[loc["start"]:loc["end"]], para)
                checked += 1
        self.assertGreater(checked, 20, "Mẫu quá ít để kết luận")

    def test_whitespace_drift_is_altered_not_rejected(self):
        """REGRESSION: đây là case bản cũ trả rejected trên mọi file thật."""
        checked = 0
        for sid in SOURCES:
            text = load_canonical(sid)
            for para in sample_paragraphs(text):
                drifted = para.replace(" ", "  ", 1).replace(". ", ".\n", 1)
                if drifted == para:
                    continue
                res = verify_quote(sid, drifted)
                self.assertEqual(
                    res["verify_status"], "altered",
                    f"{sid}: lệch whitespace mà ra {res['verify_status']} "
                    f"(ratio={res['fuzzy_ratio']}) — {para[:60]!r}",
                )
                self.assertGreaterEqual(res["fuzzy_ratio"], RATIO_ALTERED)
                loc = res["locator"]
                self.assertEqual(text[loc["start"]:loc["end"]], res["source_text"])
                checked += 1
        self.assertGreater(checked, 20)

    def test_word_drift_lands_in_review_band(self):
        checked = 0
        for sid in SOURCES:
            text = load_canonical(sid)
            for para in sample_paragraphs(text):
                words = para.split()
                if len(words) < 20:
                    continue
                # đổi ~15% số từ ở giữa đoạn -> phải rơi vào altered, không verified
                mutated = list(words)
                for i in range(len(words) // 3, len(words) // 3 + max(1, len(words) // 7)):
                    mutated[i] = "xyzzy"
                res = verify_quote(sid, " ".join(mutated))
                self.assertNotEqual(res["verify_status"], "verified")
                if res["verify_status"] == "altered":
                    self.assertGreaterEqual(res["fuzzy_ratio"], RATIO_REJECT)
                checked += 1
        self.assertGreater(checked, 10)

    def test_fabricated_quotes_rejected(self):
        fakes = [
            "Theo báo cáo của Gartner năm 2025, 73% doanh nghiệp triển khai multi-agent thất bại trong sáu tháng đầu.",
            "Nghiên cứu của Stanford chỉ ra rằng context window trên một triệu token làm giảm độ chính xác xuống còn 12 phần trăm.",
            "Anthropic công bố rằng mọi agent phải có ít nhất năm tầng kiểm duyệt trước khi ghi vào cơ sở tri thức.",
        ]
        for sid in SOURCES:
            for fake in fakes:
                res = verify_quote(sid, fake)
                self.assertEqual(
                    res["verify_status"], "rejected",
                    f"{sid}: quote bịa mà ra {res['verify_status']} "
                    f"(ratio={res['fuzzy_ratio']}) — {fake[:50]!r}",
                )
                self.assertIsNone(res["locator"])

    def test_every_verdict_passes_validate_record(self):
        """Mọi record không-rejected phải qua được cổng validate_record."""
        for sid in SOURCES:
            text = load_canonical(sid)
            for para in sample_paragraphs(text, 2):
                for quote in (para, para.replace(" ", "  ", 1)):
                    verdict = verify_quote(sid, quote)
                    if verdict["verify_status"] == "rejected":
                        continue
                    rec = make_record(sid, quote, "obs", verdict, model="test")
                    validate_record(rec)

    def test_largest_file_performance(self):
        """File 227 KB không được làm verify treo."""
        sid = max(SOURCES, key=lambda s: resolve_path(s).stat().st_size)
        text = load_canonical(sid)
        paras = sample_paragraphs(text, 2)
        if not paras:
            self.skipTest(f"{sid} không có đoạn phù hợp")
        t0 = time.perf_counter()
        for para in paras:
            verify_quote(sid, para.replace(" ", "  ", 1))
        elapsed = time.perf_counter() - t0
        self.assertLess(elapsed, 20.0, f"{sid}: fuzzy quá chậm ({elapsed:.1f}s)")


if __name__ == "__main__":
    unittest.main()
