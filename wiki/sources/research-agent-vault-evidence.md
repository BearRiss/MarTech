---
type: source
tags: [ai, ai/agent, ai/agent/deep-research, evidence, vault]
created: 2026-08-12
updated: 2026-08-12
sources: [raw/articles/1 Research Agent, 5 Agent Thông Minh Hơn Kiến Trúc Vault Bằng Chứng Cho Hệ Thống AI.md]
verified:
links:
  - "[[clm-0001-phan-tach-cung-research-trung-thuc]]"
  - "[[research-agent-vault-evidence]]"
---

# Source: 1 Research Agent, 5 Agent Thông Minh Hơn (Research Vault)

> **Nguồn gốc:** Donnie Chu, đăng 2026-05-05 tại [donniechu.com/posts/ai-research-agent-vault](https://www.donniechu.com/posts/ai-research-agent-vault). Via [Research Vault - DEV](https://dev.to/akisharan/research-vault-open-source-agentic-ai-research-assistant-2eh7) · [arXiv](https://arxiv.org/html/2604.18071v1)
> **Ngày ingest:** 2026-08-12

## Tóm tắt
Một **research agent chuyên biệt** đóng vai trò "kho bằng chứng có cấu trúc" (evidence vault) cho toàn bộ hệ thống multi-agent. Sau 3 tháng: hơn **8.000 mảnh bằng chứng** trên 16 chủ đề (2.631 claims, 2.694 findings, 2.694 source records). Điểm cốt lõi: **scraping thô ≠ research thật** — nếu dữ liệu không có cấu trúc, các agent khác không dùng được.

## Key takeaways
1. **Scraper vs Evidence Operator** — phân biệt quan trọng nhất. Scraper chỉ đọc rồi tóm tắt rồi quên; evidence operator duy trì evidence-base có cấu trúc, tích lũy qua thời gian.
2. **Chuỗi phân tách cứng:** raw input ≠ finding ≠ claim ≠ verified-knowledge ≠ task ≠ approved. Giữ hệ thống trung thực, tránh uncertainty lẫn vào văn xuôi tự tin.
3. **Research vault cấu trúc tối thiểu:** context/, config/, knowledge/, dossiers/, queue/, notes/, raw/, wiki/, health/, ops/ (+ **decisions/**, **runs/**, **raw/** — 3 thư mục hay bị bỏ qua).
4. **Research agent TUYỆT ĐỐI không:** ra quyết định giao dịch, tự đăng bài công khai, chạm secrets, biến tín hiệu yếu thành approved task.
5. **Thứ tự build đúng:** vault+identity (SOUL.md) → source plan & knowledge ledgers → verification queue → health checks → để agent khác tiêu thụ.

## Liên quan
- [[deep-research]] — concept chuyên sâu về Deep Research
- [[multi-agent-systems-tong-hop]] · [[agent-orchestration-patterns]] · [[agentic-ai-architecture]]