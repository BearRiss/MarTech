---
type: source
tags: [ai, ai/agent, ai/agent/workflow, agent, architecture, mental-model]
created: 2026-08-12
updated: 2026-08-12
sources: [raw/articles/Kiến trúc Agentic AI Mental Model để thiết kế hệ thống đa tác tử.md]
verified:
---

# Source: Kiến trúc Agentic AI — Mental Model 8 tầng

> **Nguồn gốc:** Donnie Chu, đăng 2026-05-07 tại [donniechu.com/posts/agentic-ai-architecture-mental-model](https://www.donniechu.com/posts/agentic-ai-architecture-mental-model). Kỹ sư Neha Sharma, dựa trên [Anthropic Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) + [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns)
> **Ngày ingest:** 2026-08-12

## Tóm tắt
Mental model 8 tầng để thiết kế Agentic AI, từ orchestration đến infrastructure. Multi-agent +90.2% hiệu suất nhưng ~15x token. **Kiến trúc orchestration quan trọng hơn model capability.**

## 8 tầng kiến trúc
1. **Orchestration** (Task Decomposition, Agent Selection, Plan & Execution, State & Context, Policy Enforcer)
2. **Agent Layer** (Research/Reasoning/Action/Data/Communication agents)
3. **Tools & Integrations** (Web Search, APIs, Code Exec, DBs — MCP trở thành chuẩn)
4. **Memory & Knowledge** (short/long-term, KB, episodic, user profile — cần active compaction)
5. **Monitoring & Observability** (tầng quan trọng nhất: tracing/metrics/alerts/audit)
6. **Reliability** (retry, fallback, human-in-the-loop là first-class, circuit breaker)
7. **Governance & Security** (least privilege per-agent, PII, guardrails)
8. **Foundation** (LLM providers, gateway, vector DB, queue, cache, secrets, CI/CD)

## Key takeaways
1. Token usage chiếm **80% variance hiệu suất** — tối ưu context/tool trước khi chọn model to hơn.
2. **5 pattern orchestration:** Sequential, Concurrent, Group Chat (≤3 agents), Handoff, Magentic (task-ledger).
3. Rule: dùng direct LLM call cho task đơn giản, single-agent+tools cho enterprise, multi-agent chỉ khi cần cross-domain/parallel.
4. 3 xu hướng: async execution, model tiering per role, LLM-as-judge evaluation. "Agent Factory" framing mới.

## Liên quan
- [[agentic-ai-architecture]] · [[multi-agent-systems-tong-hop]] · [[agent-orchestration-patterns]]