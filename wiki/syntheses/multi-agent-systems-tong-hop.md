---
type: synthesis
tags: [ai, ai/agent, ai/agent/workflow, agent, multi-agent, tong-hop]
created: 2026-08-12
updated: 2026-08-12
sources: [wiki/sources/multi-agent-orchestration-khi-ai-khong-du.md, wiki/sources/bon-kien-truc-multi-agent-production.md, wiki/sources/giai-ma-multi-agent-ai-react-deep-research.md, wiki/sources/kien-truc-agentic-ai-mental-model.md, wiki/sources/research-agent-vault-evidence.md, wiki/sources/codex-claude-code-hermes-kanban.md, wiki/sources/xay-personal-knowledge-base-llm-wiki.md]
verified:
---

# Synthesis: Multi-Agent Systems — Tổng hợp từ 8 nguồn

> **Loại:** synthesis (tổng hợp xuyên nhiều nguồn) — câu trả lời đáng giữ lại được file vào wiki.
> **Nguồn:** 8 bài Donnie Chu (5/2026) về multi-agent orchestration, agentic architecture, research vault, LLM Wiki.

## Bức tranh lớn
Multi-agent KHÔNG phải buzzword — là giải pháp kỹ thuật cụ thể cho 2 giới hạn cứng của single agent: **context rot** (window quá tải) + **tốc độ tuần tự**. Nhưng **không phải task nào cũng cần** — single agent match/vượt multi trên 64% task. Quyết định đúng: bắt đầu đơn giản nhất, chỉ thêm phức tạp khi cần.

## 3 insight cốt lõi xuyên suốt
1. **Context engineering là vua** — token usage chiếm 80% variance hiệu suất. Truyền *kết luận, không truyền quá trình*. Specialist bắt đầu context trắng — mọi context phải explicit include. Active compaction bắt buộc.
2. **Kiến trúc > model** — orchestration quan trọng hơn model capability (Opus4+Sonnet4 vượt Opus4 đơn 90.2%). Chọn pattern theo workload (cost/latency/accuracy/scale).
3. **Multi-agent = đội nhóm, không phải 1 agent to** — hub-and-spoke, mỗi agent chuyên một việc, coordinator điều phối. Tương lai: "fleet of agents" (Agent Factory), không phải "một agent làm tất cả".

## Khung quyết định (áp dụng ngay)
```
Task phức tạp không? 
 ├─ Không → Single LLM call / Workflow
 └─ Có, cần nhiều domain/parallel →
      ├─ Cross-domain + cần song song → Multi-agent
      ├─ Accuracy tuyệt đối, volume thấp → Reflexive
      ├─ Enterprise 10K-50K docs/ngày → Hierarchical
      ├─ Latency ưu tiên → Parallel
      └─ Chi phí tối ưu → Hierarchical-Optimized (semantic cache + model routing)
```

## Mối liên hệ với Bộ Não Thứ 2 của BOSS
- **LLM Wiki (Karpathy)** = pattern nền của MarTech vault này (raw/wiki/schema) — đã xác nhận trong bài "45 phút".
- **Research vault** = phiên bản mở rộng với evidence-based (claims/findings/verified) — nếu BOSS muốn nâng cấp Bộ Não 2 sau này.
- **Agent orchestration** = áp dụng để tối ưu các workflow (vd: pipeline ingest, research nhiều nguồn) — nối với [[graph-engineering]].
- **CLAUDE.md 21 quy tắc** = gợi ý tinh chỉnh `.hermes.md` (giữ ngắn, goal-driven, memory).

## Điểm cần BOSS lưu ý
- Multi-agent **tốn token (~15x chat)** — chỉ dùng khi task value đủ cao. Với Bộ Não Thứ 2 ở quy mô hiện tại, **single-agent + wiki (pattern hiện tại) là tối ưu**.
- Khi wiki >100-200 bài → cân nhắc semantic search fallback (đúng ngưỡng mở khóa qmd trong schema).

## Liên quan
- [[agent-orchestration-patterns]] · [[agentic-ai-architecture]] · [[graph-engineering]] · [[xay-personal-knowledge-base-llm-wiki]] · [[codex-claude-code-hermes-kanban]]