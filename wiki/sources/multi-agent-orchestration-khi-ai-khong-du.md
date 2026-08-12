---
type: source
tags: [ai, ai/agent, ai/agent/workflow, agent, orchestration, hub-spoke, failure]
created: 2026-08-12
updated: 2026-08-12
sources: [raw/articles/Multi-Agent Orchestration Khi một AI không còn đủ.md]
verified:
---

# Source: Multi-Agent Orchestration — Khi một AI không còn đủ

> **Nguồn gốc:** Donnie Chu, đăng 2026-05-02 tại [donniechu.com/posts/multi-agent-orchestration](https://www.donniechu.com/posts/multi-agent-orchestration). Via [Azure](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns) · [Databricks](https://www.databricks.com/blog/multi-agent-supervisor-architecture-orchestrating-enterprise-ai-scale) · [arXiv](https://arxiv.org/html/2503.13657v1)
> **Ngày ingest:** 2026-08-12

## Tóm tắt
Multi-agent orchestration xây "đội nhóm": mỗi agent chuyên một việc, một coordinator điều phối. Anthropic: Opus 4 lead + Sonnet 4 specialists vượt single-agent **90.2%**. McKinsey: 23% tổ chức đã scale agentic AI, 62% đang thử nghiệm.

## Key takeaways
1. **3 giới hạn single agent:** Context overload, No specialization, No coordination. Ba focused agents song song luôn vượt một generalist.
2. **Hub-and-spoke:** Hub (coordinator) phân rã task, chọn specialist, truyền context, lắp ráp. Spokes (specialists) không nói chuyện trực tiếp, chỉ qua coordinator.
3. **Quy tắc bị vi phạm nhất:** Specialist KHÔNG tự động kế thừa conversation history của coordinator — bắt đầu context trắng. **Mọi context phải explicitly include trong prompt** — không ngoại lệ.
4. **3 failure mode:** narrow decomposition, lost context, telephone effect (nuance pha loãng qua các agent — fix: include original source ở mọi stage).
5. **Framework:** LangGraph (47M downloads), CrewAI, AutoGen/AG2. Protocols: MCP (tool), A2A (agent-to-agent).

## Liên quan
- [[multi-agent-systems-tong-hop]] · [[agent-orchestration-patterns]] · [[agentic-ai-architecture]]