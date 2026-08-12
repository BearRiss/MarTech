---
type: source
tags: [ai, ai/agent, martech, second-brain, llm-wiki, karpathy, knowledge-base]
created: 2026-08-12
updated: 2026-08-12
sources: [raw/articles/Xây personal knowledge base với AI trong 45 phút - và nó tự lớn mãi.md]
verified:
---

# Source: Xây Personal Knowledge Base với AI trong 45 phút (LLM Wiki Karpathy)

> **Nguồn gốc:** Donnie Chu, đăng 2026-05-04 tại [donniechu.com/posts/xay-personal-knowledge-base-voi-ai](https://www.donniechu.com/posts/xay-personal-knowledge-base-voi-ai). Karpathy LLM Wiki pattern (16M views 4/2026). Via [HackerNoon](https://hackernoon.com/how-i-built-a-self-maintaining-knowledge-base-for-6-projects-using-claude-code-and-karpathys-llm-wiki) · [MindStudio](https://www.mindstudio.ai/blog/karpathy-llm-wiki-knowledge-base-pattern)
> **Ngày ingest:** 2026-08-12

## Tóm tắt
Pattern LLM Wiki của Karpathy: dùng AI không phải để *search* mà để *xây & duy trì* cả thư viện. Karpathy tự chứng minh bằng wiki 100 bài, 400.000 từ — không viết tay dòng nào. Chỉ 3 folder + 1 file schema, AI làm hết tổ chức.

## Key takeaways
1. **Kiến trúc 3 lớp:** `raw/` (bất biến, staging) · `wiki/` (AI quản lý, `[[wikilinks]]` + index.md) · `CLAUDE.md` (schema quan trọng nhất — biến LLM generic thành knowledge worker kỷ luật).
2. **Bắt đầu 45 phút:** 5p setup (3 folder + CLAUDE.md) → 10p dump → 30p để AI compile → ongoing vòng lặp compound → monthly health check.
3. **Hiệu quả hơn RAG ~70 lần** ở personal scale (1 API call thay vì embedding+generation) — model load toàn bộ KB vào 1 inference (200K token ≈ 150K từ).
4. **Giới hạn:** không cho enterprise scale (~150K từ context); >100-200 bài cần semantic search fallback; privacy — dùng API gửi nội dung lên, không ingest secrets; muốn offline dùng Ollama local.
5. **Roadmap community:** staleness detection, proactive discovery, finetuning endgame (bake knowledge vào weights).
6. *Đây chính là nền tảng của Bộ Não Thứ 2 của BOSS (MarTech vault này).*

## Liên quan
- [[graph-engineering-claude-14-buoc]] · [[multi-agent-systems-tong-hop]] · [[agentic-ai-architecture]]