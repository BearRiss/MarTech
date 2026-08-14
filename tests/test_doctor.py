"""Test cổng chặn clip lạc chỗ (§18 + DEC-0007).

Bối cảnh: Obsidian Web Clipper mặc định ghi vào `Clippings/` thay vì
`raw/articles/`. Lần trước 12 file dồn im lặng 2 ngày mới bị phát hiện.
Cổng này phải bắt được ngay từ file đầu tiên.
"""

import unittest
from pathlib import Path

from ingest.run import find_stray_clips
from ingest.schema import VAULT_ROOT

CLIP_FM = """---
title: Bài thử nghiệm
source: "https://example.com/bai-viet"
author: ai đó
created: 2026-08-14
---

Nội dung.
"""


class TestStrayClipGuard(unittest.TestCase):
    def setUp(self):
        self.made = []

    def tearDown(self):
        for p in self.made:
            p.unlink(missing_ok=True)
            if p.parent != VAULT_ROOT and not any(p.parent.iterdir()):
                p.parent.rmdir()

    def _write(self, rel, text=CLIP_FM):
        p = VAULT_ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
        self.made.append(p)
        return Path(rel)

    def test_vault_currently_clean(self):
        self.assertEqual(find_stray_clips(), [], "Vault đang có clip lạc chỗ")

    def test_catches_clip_in_clippings_folder(self):
        rel = self._write("Clippings/test-stray-clip.md")
        self.assertIn(rel, find_stray_clips())

    def test_catches_clip_anywhere_outside_raw(self):
        for rel in ("test-stray-root.md", "wiki/test-stray-wiki.md"):
            with self.subTest(rel=rel):
                r = self._write(rel)
                self.assertIn(r, find_stray_clips())

    def test_ignores_clips_inside_raw(self):
        """raw/articles là ĐÍCH đúng — không được báo động ở đó."""
        rel = self._write("raw/articles/test-legit-clip.md")
        self.assertNotIn(rel, find_stray_clips())

    def test_ignores_notes_without_clipper_frontmatter(self):
        """Ghi chú thường của BOSS không có `source: <url>` -> không phải clip."""
        rel = self._write("test-note-thuong.md", "---\ntitle: ghi chú tay\n---\n\nnội dung\n")
        self.assertNotIn(rel, find_stray_clips())

    def test_ignores_plain_markdown(self):
        rel = self._write("test-khong-frontmatter.md", "# Tiêu đề\n\nnội dung\n")
        self.assertNotIn(rel, find_stray_clips())


if __name__ == "__main__":
    unittest.main()
