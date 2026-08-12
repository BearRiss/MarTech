# wiki/ — Nội dung do Ana viết & bảo trì

> Đây là **artifact LLM** — Ana toàn quyền ghi/sửa/bảo trì. BOSS đọc; Ana viết.
> Tất cả page tuân theo frontmatter + quy tắc trong `.hermes.md` (§3).

## Cấu trúc

```
wiki/
├── concepts/     # trang khái niệm (vd. RAG, Agentic Workflow, MCP)
├── entities/     # trang thực thể (công ty, sản phẩm, người, framework — vd. LangChain, n8n)
├── sources/      # trang tóm tắt 1 nguồn (1 file/nguồn đã ingest)
└── syntheses/    # trang tổng hợp/so sánh/thesis xuyên nhiều nguồn (kết quả query đáng giữ)
```

## Quy tắc chung

- Mỗi trang có **frontmatter**: `type`, `tags`, `created`, `updated`, `sources`, `verified`.
- Dùng **`[[wikilink]]`** Obsidian để cross-reference.
- Khi có mâu thuẫn: **không xoá** dữ liệu cũ, ghi `⚠️ Superseded by [[...]]`.
- Trang `sources/` luôn kèm link tới file raw gốc + danh sách trang đã update.
- Không có `README` cho từng thư mục con — convention nằm ở `.hermes.md` và file này.
