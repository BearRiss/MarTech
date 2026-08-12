---
type: source
tags: [ai, ai/agent, ai/agent/workflow, agent, codex, claude-code, hermes, kanban]
created: 2026-08-12
updated: 2026-08-12
sources: [raw/articles/Codex xây dựng. Claude Code review. Hermes điều phối. Tất cả trên một Kanban board.md]
verified:
---

# Source: Codex build · Claude Code review · Hermes orchestrate (Kanban)

> **Nguồn gốc:** Donnie Chu, đăng 2026-05-18 tại [donniechu.com/posts/codex-claude-code-hermes-goal-kanban-multi-agent](https://www.donniechu.com/posts/codex-claude-code-hermes-goal-kanban-multi-agent). Via [The Unwind AI](https://www.theunwindai.com/p/goal-in-claude-code-codex-and-hermes-agent) · [Hermes Kanban Docs](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban) · [Claude Code /goal](https://code.claude.com/docs/en/goal)
> **Ngày ingest:** 2026-08-12

## Tóm tắt
Ba công cụ AI coding hội tụ một workflow: **Codex** build, **Claude Code** review, **Hermes** orchestrate — theo dõi trên 1 Kanban board. Chìa khóa: lệnh `/goal` cho agent tự loop đến khi điều kiện hoàn thành.

## Key takeaways
1. **`/goal`** = đặt điều kiện hoàn thành → agent tự loop (plan→edit→run→verify→repeat) đến khi đáp ứng. Evaluator (Claude Haiku) phán quyết yes/no dựa trên output surfaced. Yêu cầu Claude Code v2.1.139+, Hermes v0.13.0+.
2. **Điều kiện phải chứng minh được trực tiếp** (vd "npm test exits 0") — không dùng "code đẹp hơn".
3. **Hermes Kanban** = durable message queue + state machine (SQLite `~/.hermes/kanban.db`), khác delegate_task (RPC chặn). 9 collaboration patterns, dispatcher 60s/tick, circuit breaker sau 5 fail.
4. **Use case:** developer solo, migration, team automation, multi-project management.

## Liên quan
- [[multi-agent-systems-tong-hop]] · [[agent-orchestration-patterns]] · [[agentic-ai-architecture]]