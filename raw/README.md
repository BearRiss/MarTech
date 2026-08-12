# raw/ — Nguồn gốc (BẤT BIẾN)

> Đây là **source of truth** của wiki. Mọi file nguồn do BOSS đưa vào đều nằm ở đây, phân loại theo loại.
> **Ana TUYỆT ĐỐI không sửa/xoá/di chuyển file trong `raw/`** — chỉ đọc khi ingest.

## Cấu trúc

```
raw/
├── articles/       # bài viết web đã clip bằng Obsidian Web Clipper (markdown)
├── pdfs/           # PDF / whitepaper / report
├── notes/          # note họp, Slack export, email
├── transcripts/    # video / podcast transcript
└── assets/         # ảnh/hình đã download local (Obsidian attachment folder)
```

## Quy ước đặt tên file nguồn

- kebab-case, không dấu: `vi-du-agentic-ai-2026.md`
- Ghi rõ loại + năm/nội dung trong tên để dễ tìm.

## Cách đưa nguồn vào

- **Bài web:** dùng **Obsidian Web Clipper** (đặt **Base folder = `raw/articles`**) → bài clip lưu thẳng vào `raw/articles/`. (KHÔNG tạo thư mục `Clippings` riêng.)
- **PDF/note/transcript:** kéo-thả hoặc lưu trực tiếp vào thư mục tương ứng.
- Sau khi có nguồn, bảo Ana **ingest** nó (theo `.hermes.md` §4).
