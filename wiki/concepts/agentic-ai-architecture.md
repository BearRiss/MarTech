---
type: concept
tags: [ai, ai/agent, ai/agent/workflow, agent, architecture, mental-model, layers]
created: 2026-08-12
updated: 2026-08-12
sources: [wiki/sources/kien-truc-agentic-ai-mental-model.md, wiki/sources/multi-agent-orchestration-khi-ai-khong-du.md, wiki/sources/giai-ma-multi-agent-ai-react-deep-research.md]
verified:
---

# Agentic AI Architecture (Mental Model 8 tầng)

Hệ thống Agentic AI không chỉ là chatbot thông minh hơn — là một **kiến trúc hoàn chỉnh gồm 8 tầng**, nơi nhiều agent phối hợp để hoàn thành tác vụ phức tạp. Trade-off cốt lõi: multi-agent +90.2% hiệu suất nhưng ~15x token.

## 8 tầng (từ orchestration → infrastructure)
| Tầng | Vai trò | Nội dung chính |
|---|---|---|
| **1. Orchestration** | Bảng điều khiển trung tâm | Task Decomposition, Agent Selection, Plan & Execution, State & Context, Policy Enforcer. Nơi đặt ranh giới Workflows vs Agents |
| **2. Agent Layer** | Các agent chuyên biệt | Research, Reasoning, Action, Data, Communication agents |
| **3. Tools & Integrations** | Agent không có tool = chatbot | Web Search, APIs, Code Exec, DBs, File/Doc. **MCP** = chuẩn thống nhất tool discovery |
| **4. Memory & Knowledge** | "Bộ não lưu trữ" (hay bị underestimate) | Short-term (context), Long-term (vector DB), KB, Episodic, User/Org profile. Cần **active compaction** khi context phình |
| **5. Monitoring & Observability** | **Tầng quan trọng nhất** | Tracing, Metrics, Alerts, Audit. Non-deterministic → monitoring truyền thống không đủ |
| **6. Reliability** | Xử lý lỗi multi-step | Retry/Backoff, Fallback, Human-in-the-loop (first-class, không phải edge case), Circuit breaker |
| **7. Governance & Security** | Khi agent ghi DB/gửi mail/trade | Least privilege per-agent, PII, guardrails. *Mỗi agent tự enforce access của identity gốc* |
| **8. Foundation** | Lớp nền cross-cutting | LLM providers, gateway, vector DB, queue/event bus, cache, secrets, CI/CD |

## Sự thật quan trọng
- **Token usage chiếm 80% variance hiệu suất** — nhiều hơn cả chọn model. → Tối ưu context & tool usage trước khi chọn model to hơn.
- **Kiến trúc orchestration quan trọng hơn model capability** — Opus 4 + Sonnet 4 vượt Opus 4 đơn 90.2%.

## Workflow vs Agent (chọn đúng)
- **Task đơn giản** → 1 LLM call với prompt tốt.
- **Task trung bình** (bước cố định) → **Workflow** (dễ debug, biết trước từng bước).
- **Task phức tạp** (mở, không biết số bước) → **Agent**.
- Câu hỏi phân biệt: *task này viết thành quy trình ổn định được không?* Được → Workflow; không → Agent.

## Khi nào nên quan tâm
- Workflow ≥5 bước với phân nhánh logic phức tạp
- Cần nhiều domain expertise trong cùng quy trình
- Research, code review, document processing tự động
- Time-to-result là KPI + parallelization giúp ích

## Xu hướng (giữa 2026)
1. **Async multi-agent execution** — từ sequential subagent sang truly parallel.
2. **Model tiering per role** — classification/extraction dùng model rẻ, chỉ reasoning/synthesis dùng model to.
3. **LLM-as-judge evaluation** (rubric: factual accuracy, citation quality, tool efficiency) thay exact-match.
- **"Agent Factory"** — generate/deploy/govern cả fleet agents (framing mới về scale).

## Liên quan
- [[agent-orchestration-patterns]] · [[multi-agent-systems-tong-hop]] · [[research-agent-vault-evidence]] · [[codex-claude-code-hermes-kanban]]