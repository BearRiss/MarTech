---
type: concept
tags: [ai, ai/agent, ai/agent/deep-research, agent, deep-research, react, anthropic]
created: 2026-08-12
updated: 2026-08-12
sources: [wiki/sources/giai-ma-multi-agent-ai-react-deep-research.md, wiki/sources/kien-truc-agentic-ai-mental-model.md, wiki/sources/research-agent-vault-evidence.md]
verified:
---

# Deep Research (Multi-Agent)

**Deep Research** là ứng dụng multi-agent điển hình nhất: một hệ thống gồm nhiều agent phối hợp để **nghiên cứu sâu một chủ đề mở** — không biết trước cần bao nhiêu bước — rồi tổng hợp thành báo cáo có trích dẫn nguồn. Ví dụ nổi bật: Deep Research của Anthropic/OpenAI/LangChain.

## Vì sao cần Deep Research (2 giới hạn single agent)

Single agent giỏi nhưng có 2 giới hạn cứng mà bài toán "nghiên cứu sâu" phơi bày rõ nhất:

1. **Context rot** — AI xử lý context qua attention của Transformer: mỗi token tính quan hệ với mọi token khác (100K token = 10 tỷ phép tính quan hệ). Context càng dài, attention càng phân tán → model "quên" hoặc ưu tiên sai. Nghiên cứu nhiều chủ đề trong 1 window làm các ngữ cảnh lẫn vào nhau.
2. **Tốc độ tuần tự** — single agent chỉ làm 1 việc mỗi lần. Nghiên cứu 3 chủ đề = 3 lần tìm kiếm nối tiếp.

→ Multi-agent giải quyết bằng phân tán context + song song hóa.

## Kiến trúc 3 vai trò (blueprint thực tế)

```
              ┌────────────────────────────────────┐
              │   LeadResearcher (Main Agent)      │
              │  làm rõ scope · lập kế hoạch       │
              │  spawn sub-agents · tổng hợp cuối  │
              └──────────────┬─────────────────────┘
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
       Sub-Agent 1     Sub-Agent 2   Sub-Agent 3
       (sub-topic)     (sub-topic)   (sub-topic)
       tìm→đánh giá    ← chạy vòng lặp research riêng →
              └──────────────┼──────────────┘
                             ▼
                   CitationAgent (map claim → nguồn)
```

| Vai trò | Nhiệm vụ |
|---|---|
| **LeadResearcher** | Nhận yêu cầu, làm rõ scope, lập kế hoạch, tạo sub-agents, tổng hợp kết quả cuối |
| **Sub-Agents** | Mỗi agent 1 sub-topic, chạy vòng lặp tìm kiếm riêng (tìm → đánh giá → refine query → tìm tiếp), trả về bản tóm tắt đã lọc |
| **CitationAgent** | Xử lý báo cáo cuối, map từng claim về source gốc |

## 2 cơ chế cốt lõi

1. **Context isolation** — mỗi sub-agent có context window riêng, chỉ biết sub-task của mình. Lead Agent chỉ nhận *kết luận tóm tắt*, không nhận raw data. Nguyên tắc: **"truyền kết luận, không truyền quá trình"**.
2. **Parallel execution** — Lead Agent spawn 3-5 sub-agents cùng lúc, mỗi agent dùng 3+ tool song song. Cắt thời gian tới **90%**.

## Chi phí & hiệu quả (sự thật phải biết)

- **Hiệu suất:** multi-agent (Claude Opus 4 orchestrator + Sonnet 4 sub-agents) vượt single-agent Opus 4 đơn lẻ **90.2%** trên internal research eval — đặc biệt rõ với bài toán cần khám phá nhiều hướng độc lập đồng thời.
- **Chi phí:** tốn **~15x token so với chat thông thường**; **80% variance hiệu suất do token usage**. → Chỉ dùng khi **task value đủ cao** để bù chi phí.
- **Giá thị trường:** customize Deep Research enterprise ~$10,000–$20,000/dự án.

## Best practices (từ thực tế Anthropic)

- **Interleaved thinking:** sub-agent sau mỗi kết quả tool tự đánh giá chất lượng và refine query tiếp theo — không chạy script cứng.
- **Clean kết quả trước khi trả về:** 30,000 chữ raw → 3,000 chữ tóm tắt có cấu trúc. *Đây là bước tiết kiệm token quan trọng nhất.*
- **Persist plan vào Memory ngay từ đầu** — context >200K token bị truncate, plan cần tồn tại độc lập.
- **Query ngắn-rộng rồi thu hẹp dần** thay vì dài-cụ thể ngay từ đầu.
- **Tool-testing agent** tự viết lại mô tả tool lỗi → giúp agent sau tránh sai — giảm 40% thời gian.

## Khi nào dùng / KHÔNG nên dùng

**NÊN dùng:** nghiên cứu thị trường, phân tích dữ liệu phức tạp, customer service đa tình huống, knowledge base doanh nghiệp — bài toán mở, nhiều nguồn, không biết trước số bước.

**KHÔNG nên dùng:**
- Task cần **shared context chặt** (lập trình với nhiều dependencies).
- Task ít phần **parallelizable**.
- Task value thấp (< chi phí 15x token).
- → Khi đó dùng Workflow hoặc single agent (xem [[agent-orchestration-patterns]]).

## Mối liên hệ với hệ thống của BOSS

- **Deep Research ↔ Research Vault:** research agent chuyên biệt cung cấp evidence-base có cấu trúc (claims/findings/verified) — cực kỳ phù hợp để nâng cấp Bộ Não Thứ 2 sau này (xem [[research-agent-vault-evidence]]).
- **Deep Research ↔ Agentic Architecture:** nằm trong Tầng 1 (Orchestration) + Tầng 2 (Agent Layer) của mental model 8 tầng.
- **Deep Research ↔ Chain-of-agent (worker pattern):** thuộc họ orchestration, nối với [[agent-orchestration-patterns]].

## Liên quan
- [[giai-ma-multi-agent-ai-react-deep-research]] — nguồn chính
- [[multi-agent-systems-tong-hop]] — synthesis tổng hợp
- [[agentic-ai-architecture]] · [[agent-orchestration-patterns]] · [[research-agent-vault-evidence]]