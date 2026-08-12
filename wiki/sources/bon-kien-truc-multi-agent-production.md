---
type: source
tags: [ai, ai/agent, ai/agent/workflow, agent, orchestration, production, benchmark]
created: 2026-08-12
updated: 2026-08-12
sources: [raw/articles/Bốn kiến trúc multi-agent khi nào dùng gì và sự thật về production.md]
verified:
---

# Source: Bốn kiến trúc multi-agent — khi nào dùng gì

> **Nguồn gốc:** Donnie Chu, đăng 2026-05-06 tại [donniechu.com/posts/agent-orchestration-patterns](https://www.donniechu.com/posts/agent-orchestration-patterns). Nghiên cứu Kulkarni & Kulkarni [arXiv:2603.22651](https://arxiv.org/abs/2603.22651) + Hu Wei [arXiv:2604.18071](https://arxiv.org/abs/2604.18071) + [Azure AI Agent Design Patterns](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns)
> **Ngày ingest:** 2026-08-12

## Tóm tắt
Benchmark trên **10.000 tài liệu SEC** qua 5 LLM so sánh 4 kiến trúc multi-agent. Kết luận: **thêm agent không tự động tốt hơn** — single agent được cấu hình tốt match/vượt multi-agent trên 64% task. Multi-agent chỉ +2.1 điểm accuracy nhưng gấp đôi chi phí, 10-30x latency.

## Bảng benchmark (Claude 3.5 Sonnet)
| Kiến trúc | F1 | Latency p50 | Chi phí/doc |
|---|---|---|---|
| Sequential | 0.903 | 38.7s | $0.187 |
| Parallel | 0.914 | 21.3s | $0.221 |
| Hierarchical | 0.929 | 46.2s | $0.261 |
| Reflexive | 0.943 | 74.1s | $0.430 |
| **Hierarchical-Optimized** | 0.924 | 30.2s | **$0.148** |

## Key takeaways
1. **Reflexive** F1 cao nhất nhưng tốn 2.3x chi phí, p99 lên 247s; tụt xuống dưới Hierarchical khi >50K docs/ngày.
2. **Hierarchical Supervisor** = cân bằng cost-accuracy tốt nhất (98.5% F1 của Reflexive tại 60.7% chi phí) — khởi điểm tốt nhất cho production.
3. **Parallel** nhanh nhất (1.84x Sequential) nhưng kém hiệu quả token nhất (2.43%).
4. **5 failure mode** production: hallucination cascade, context overflow, unbounded loop, tool misuse, cascading timeout.
5. **Gartner:** >40% pilot AI agent bị huỷ vào 2027 — không phải model fail mà orchestration layer fail.

## Liên quan
- [[agent-orchestration-patterns]] · [[multi-agent-systems-tong-hop]] · [[agentic-ai-architecture]]