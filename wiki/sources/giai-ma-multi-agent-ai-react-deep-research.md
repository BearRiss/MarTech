---
type: source
tags: [ai, ai/agent, ai/agent/deep-research, agent, react, deep-research, anthropic]
created: 2026-08-12
updated: 2026-08-12
sources: [raw/articles/Giải mã Multi-Agent AI Từ ReAct Loop đến Deep Research Enterprise.md]
verified:
---

# Source: Giải mã Multi-Agent AI — ReAct → Deep Research

> **Nguồn gốc:** Donnie Chu, đăng 2026-05-19 tại [donniechu.com/posts/giai-ma-multi-agent-ai-react-deep-research](https://www.donniechu.com/posts/giai-ma-multi-agent-ai-react-deep-research). Via [Anthropic Engineering](https://www.anthropic.com/engineering/multi-agent-research-system) · [LangChain](https://blog.langchain.com/open-deep-research/) · [Redis](https://redis.io/blog/ai-agent-architecture/)
> **Ngày ingest:** 2026-08-12

## Tóm tắt
Giải mã multi-agent từ khái niệm cơ bản (ReAct loop) tới Deep Research. Agent ≠ "AI thông minh hơn" — Agent là AI **biết tự động tay** (gọi tool, lập kế hoạch, tự điều chỉnh). Multi-agent giải 2 giới hạn single agent: **context rot** (window quá tải) + **tốc độ tuần tự**.

## Key takeaways
1. **ReAct** = Reasoning + Acting: suy nghĩ → hành động → quan sát → suy nghĩ tiếp, đến khi xong.
2. **Workflow vs Agent:** task viết thành quy trình ổn định được → Workflow; không được → Agent. *Bắt đầu đơn giản nhất.*
3. **2 cơ chế cốt lõi multi-agent:** Context isolation (mỗi sub-agent window riêng; "+truyền kết luận, không truyền quá trình") + Parallel execution.
4. **Anthropic:** multi-agent (Opus 4 orchestrator + Sonnet 4 sub-agents) vượt single-agent **90.2%** trên research eval; nhưng tốn **~15x token** — chỉ dùng khi task value đủ cao.
5. **Deep Research blueprint:** LeadResearcher + 3-5 Sub-Agents (song song, interleaved thinking, clean kết quả trước khi trả về) + CitationAgent (map claim về nguồn).

## Liên quan
- [[deep-research]] — concept chuyên sâu về Deep Research (multi-agent)
- [[multi-agent-systems-tong-hop]] · [[agent-orchestration-patterns]] · [[agentic-ai-architecture]]