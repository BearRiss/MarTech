# Index — Bộ Não Thứ 2 (MarTech / AI / Agent)

> **Catalog toàn bộ trang trong vault.** Chia theo: Concepts / Entities / Sources / Syntheses (wiki) · Skills · Notes · Security.

## Concepts

- [Agentic AI](wiki/concepts/agentic-ai.md) — AI chủ động hành động nhiều bước; model+tools+memory+loop (cập nhật 2026-08-12)
- [AI Agent](wiki/concepts/ai-agent.md) — thực thể agent; phân biệt agent vs agentic (cập nhật 2026-08-12)
- [Graph Engineering](wiki/concepts/graph-engineering.md) — nhìn workflow agent như đồ thị; 14 bước tối ưu (cập nhật 2026-08-12)
- [Agent Workflow Topology](wiki/concepts/agent-workflow-topology.md) — node/edge/parallel/barrier/verifier/model-tiering (cập nhật 2026-08-12)
- [Reasoning Plumbing Verification](wiki/concepts/reasoning-plumbing-verification.md) — tách 3 loại công việc; agent chỉ dành cho reasoning (cập nhật 2026-08-12)
- [Agent Orchestration Patterns](wiki/concepts/agent-orchestration-patterns.md) — 4 pattern multi-agent + hub-and-spoke + failure modes (cập nhật 2026-08-12)
- [Agentic AI Architecture](wiki/concepts/agentic-ai-architecture.md) — mental model 8 tầng; token chiếm 80% variance (cập nhật 2026-08-12)
- [Deep Research](wiki/concepts/deep-research.md) — multi-agent research sâu; LeadResearcher + Sub-Agents + CitationAgent (cập nhật 2026-08-12)

## Entities

<!-- - [Tên thực thể](wiki/entities/ten-thuc-the.md) — 1 dòng tóm tắt (cập nhật YYYY-MM-DD) -->

## Playbooks

- [Làm YouTube bằng AI 2026](wiki/playbooks/lam-youtube-bang-ai-quy-trinh.md) — 5 bước: tìm key → setup kênh → viết content AI → voice/ảnh → edit/SEO (draft)

## Sources

- [Agentic AI là gì (demo)](wiki/sources/vi-du-agentic-ai-2026.md) — bài demo khởi tạo về Agentic AI (cập nhật 2026-08-12)
- [Graph Engineering với Claude](wiki/sources/graph-engineering-claude-14-buoc.md) — Donnie Chu, 14 bước tối ưu workflow agent (cập nhật 2026-08-12)
- [Full Quy Trình Làm YouTube Bằng AI](wiki/sources/lam-youtube-bang-ai-2026-full-quy-trinh.md) — Thanh Hai, video 4h làm YouTube AI từ A–Z (cập nhật 2026-08-12)
- [Learning Resources – The MarTech Hub](wiki/sources/learning-resources-martech-hub.md) — 4 trụ cột MarTech: strategy/CRM/data/AI (cập nhật 2026-08-12)
- [Research Agent Vault](wiki/sources/research-agent-vault-evidence.md) — evidence-based research agent, 8K bằng chứng (cập nhật 2026-08-12)
- [Bốn kiến trúc multi-agent](wiki/sources/bon-kien-truc-multi-agent-production.md) — benchmark 10K docs SEC; khi nào dùng pattern nào (cập nhật 2026-08-12)
- [Giải mã Multi-Agent AI](wiki/sources/giai-ma-multi-agent-ai-react-deep-research.md) — ReAct → Deep Research; context isolation + parallel (cập nhật 2026-08-12)
- [Kiến trúc Agentic AI Mental Model](wiki/sources/kien-truc-agentic-ai-mental-model.md) — 8 tầng kiến trúc, 5 pattern orchestration (cập nhật 2026-08-12)
- [Multi-Agent Orchestration](wiki/sources/multi-agent-orchestration-khi-ai-khong-du.md) — hub-and-spoke, quy tắc context trắng, 3 failure mode (cập nhật 2026-08-12)
- [CLAUDE.md 106K stars](wiki/sources/claude-md-21-quy-tac-github-trending.md) — 4 nguyên tắc + 21 quy tắc context file (cập nhật 2026-08-12)
- [Codex/Claude Code/Hermes Kanban](wiki/sources/codex-claude-code-hermes-kanban.md) — /goal + Kanban orchestration (cập nhật 2026-08-12)
- [Xây PKB với AI 45 phút](wiki/sources/xay-personal-knowledge-base-llm-wiki.md) — LLM Wiki Karpathy, nền tảng của Bộ Não Thứ 2 (cập nhật 2026-08-12)

## Syntheses

- [Multi-Agent Systems tổng hợp](wiki/syntheses/multi-agent-systems-tong-hop.md) — synthesis từ 8 nguồn: context engineering, kiến trúc>model, khung quyết định (cập nhật 2026-08-12)

## Security (raw/security)

- [Zero-Trust](raw/security/Zero-Trust.md) — Hiến pháp an ninh Zero-Trust (toàn văn)
- [Quy trình kiểm tra an ninh](raw/security/quy-trinh-kiem-tra-an-ninh.md) — quy trình audit 6 bước + allowlist
- [Skills-Internet](raw/security/skills-internet.md) — sổ cái audit (append-only)

## Notes (raw/notes)

- [Daily 2026-08-11](raw/notes/daily-2026-08-11.md) — nhật ký quá trình Zero-Trust + vetting skills
- [Daily 2026-08-12](raw/notes/daily-2026-08-12.md) — nhật ký thiết lập font, skills, agent-reach, wiki

## Skills (skills/)

- [Kho kỹ năng](skills/index.md) — toàn bộ 91 skills chia theo mục đích sử dụng
- [README](skills/README.md) — cách dùng & quy ước thêm skill mới

## Evidence (knowledge/) — lớp bằng chứng

> Lớp bằng chứng có cấu trúc (chuỗi raw→finding→claim→verified→task). Chỉ BOSS mới duyệt lên `verified/`.

- [sources.jsonl](knowledge/sources.jsonl) — 12 nguồn đã đăng ký (tier, derived_from)
- [findings.jsonl](knowledge/findings.jsonl) — 8 quan sát nguyên tử (quote + locator)
- Claims: [CLM-0001](knowledge/claims/clm-0001-phan-tach-cung-research-trung-thuc.md) · [CLM-0002](knowledge/claims/clm-0002-multi-agent-vuot-single-90pt2.md) · [CLM-0003](knowledge/claims/clm-0003-research-vault-8000-bang-chung.md)
- [Queue rà soát](queue/verification-review.md) — claim chờ BOSS duyệt
- [Run 2026-08-12-01](runs/run-2026-08-12-01.md) — receipt ingest seed
