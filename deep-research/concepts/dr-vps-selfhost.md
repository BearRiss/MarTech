---
uid: concept-dr-vps-selfhost
type: concept
name: VPS self-host
aliases: ["tự host VPS"]
evidence_tier: verified-finding
source_raw: "[[raw/agent-output/deep-research/2026-08-14/OUTPUT_1_INVENTORY.md#concepts]]"
tags: [dang-dung]
---

# VPS self-host

**Định nghĩa (2 câu):** Triển khai dịch vụ trên VPS riêng, chi phí 0đ/tháng. Đây là khái niệm cốt lõi xuất hiện xuyên suốt 17 trục khảo sát T1-T17.

**Ví dụ đời thường:** Khi dùng Tavily API, bạn cần **API key** để xác thực, bị **rate limit** 1000 request/tháng miễn phí, và kết quả trả về dạng **structured-output** JSON để RAG pipeline xử lý tiếp.

**Tại sao quan trọng:** Không nắm khái niệm này → thiết kế toolchain sai, vượt quota, vi phạm ToS, hoặc không khai thác được toàn bộ năng lực công cụ.

## Khái niệm họ hàng
- [[concept-dr-link-rot]]
- [[concept-dr-web-scraping]] • [[concept-dr-anti-bot]] • [[concept-dr-residential-proxy]] • [[concept-dr-headless-browser]]
- [[concept-dr-agent-framework]] • [[concept-dr-local-llm]] • [[concept-dr-structured-output]] • [[concept-dr-rag]]

## Liên quan đến tool
- Xem các tool note có 

## Tham chiếu gốc
[[raw/agent-output/deep-research/2026-08-14/OUTPUT_1_INVENTORY.md#concepts]]
[[raw/agent-output/deep-research/2026-08-14/OUTPUT_2_CAPABILITY_MATRIX.md#concepts]]
