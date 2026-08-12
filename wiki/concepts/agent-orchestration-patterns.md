---
type: concept
tags: [ai, ai/agent, ai/agent/workflow, agent, orchestration, pattern, production]
created: 2026-08-12
updated: 2026-08-12
sources: [wiki/sources/bon-kien-truc-multi-agent-production.md, wiki/sources/kien-truc-agentic-ai-mental-model.md, wiki/sources/multi-agent-orchestration-khi-ai-khong-du.md]
verified:
---

# Agent Orchestration Patterns

**Orchestration** là cách các agent được **kết nối và điều phối**. Câu hỏi thực sự không phải "có nên dùng multi-agent không" mà là "kết nối theo cách nào". Đây là nơi hầu hết hệ thống fail trong production.

## Cảnh báo đầu tiên (quan trọng)
**Thêm agent không tự động tốt hơn.** Single agent được cấu hình tốt match/vượt multi-agent trên **64% task** (Princeton NLP). Multi-agent chỉ +2.1 điểm accuracy nhưng gấp đôi chi phí, 10-30x latency. → *Hỏi trước: task này có thực sự cần nhiều agent không?*

## 4 pattern cơ bản (benchmark trên 10.000 tài liệu SEC)
| Pattern | Cách hoạt động | Ưu | Nhược |
|---|---|---|---|
| **Sequential** | Agent A→B→C tuyến tính, tích lũy context | Đơn giản, dễ debug, ổn định khi scale lớn (>75K docs/ngày) | Token tăng theo chuỗi; lỗi đầu kế thừa về sau |
| **Parallel** (fan-out + merge) | Router gửi task độc lập song song, merge agent tổng hợp | Nhanh nhất (1.84x), latency thấp | Kém hiệu quả token (2.43%); merge phức tạp khi mâu thuẫn |
| **Hierarchical** (Supervisor-Worker) | Supervisor giao task + confidence, route lại nếu thấp | Cân bằng cost-accuracy tốt nhất (98.5% F1 tại 60.7% chi phí) — khởi điểm production tốt nhất | Phức tạp hơn |
| **Reflexive** (Self-correcting loop) | Agent extract + verifier agent phê bình, retry ≤3 lần | Accuracy cao nhất (F1 0.943) | Chi phí 2.3x, latency không dự đoán (p99 247s); tụt dưới Hierarchical khi scale lớn |

## 5 pattern orchestration (Azure Architecture)
1. **Sequential** (pipeline) — multi-stage refinement, compliance
2. **Concurrent** (fan-out/fan-in) — phân tích đa chiều (financial, sentiment, ESG đồng thời)
3. **Group Chat** (roundtable, ≤3 agents) — collaboration có human; risk: conversation loops
4. **Handoff** (routing/triage) — chuyển specialist khi domain đổi; risk: infinite handoff loops
5. **Magentic** (adaptive task-ledger) — manager xây task ledger động; risk: chi phí cao, chậm hội tụ

*(Khác biệt: 4 pattern = benchmark data-driven; 5 pattern = Azure chuẩn hóa. Có thể xem bổ sung nhau.)*

## Hub-and-spoke (pattern nền tảng)
Mọi multi-agent hiệu quả theo hub-and-spoke: **Hub** (coordinator) phân rã task, chọn specialist, truyền context, lắp ráp; **Spokes** (specialists) chỉ giao tiếp qua hub, mỗi agent chuyên một việc.

## Quy tắc vàng (bị vi phạm nhiều nhất)
> **Specialist agents KHÔNG tự động kế thừa conversation history của coordinator — bắt đầu context trắng.** Mọi context cần thiết phải **explicitly include** trong prompt. Không có ngoại lệ.

## Failure modes production
- Hallucination cascade · Context overflow · Unbounded loop (retry vô hạn) · Tool misuse · Cascading timeout
- 3 failure mode phổ biến nhất (150+ traces): **narrow decomposition, lost context, telephone effect** (fix: include original source ở mọi stage).
- **Gartner:** >40% pilot huỷ vào 2027 — orchestration layer fail, không phải model.

## Chọn pattern nào
- Task đơn giản (<10 trường) → **Sequential**
- Latency là ưu tiên → **Parallel**
- Enterprise 10K-50K docs/ngày → **Hierarchical** (khởi điểm tốt nhất)
- Accuracy tuyệt đối, volume thấp → **Reflexive**
- Tối ưu chi phí → **Hierarchical-Optimized** (thêm semantic caching + model routing + adaptive retry)

## Liên quan
- [[graph-engineering]] — nền tảng topology
- [[multi-agent-systems-tong-hop]] · [[agentic-ai-architecture]] · [[codex-claude-code-hermes-kanban]]