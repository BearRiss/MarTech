---
type: concept
tags: [ai, ai/agent, ai/agent/workflow, agent, efficiency, cost, reasoning, verification]
created: 2026-08-12
updated: 2026-08-12
sources: [wiki/sources/graph-engineering-claude-14-buoc.md]
verified:
---

# Reasoning · Plumbing · Verification (tách 3 loại công việc)

Điểm đáng giá nhất của bài "Graph Engineering" (Donnie Chu, 2026): ép bạn tách **ba thứ thường bị trộn lẫn** trong một agent — **reasoning**, **plumbing** và **verification**.

## 3 loại công việc
| Loại | Bản chất | Nên dùng gì? |
|---|---|---|
| **Reasoning** (suy luận) | Cần phán đoán, quyết định, sáng tạo | **Model / agent** |
| **Plumbing** (nối ống) | flatten, dedupe, filter, route theo nhánh, định dạng | **Code thuần** (JS/Python) — deterministic, tức thì |
| **Verification** (kiểm chứng) | Phản biện, chấm điểm, bác bỏ | Lớp verifier / judge (có thể model hoặc quy tắc) |

## Vì sao tách lại quan trọng
- Nhiều team dùng **model cho cả 3 loại** → **trả tiền** cho những việc code thuần có thể làm deterministic và tức thì.
- Khi nhận ra điều này → **giảm token**, hệ thống **dễ debug** hơn.
- **Agent nên dành cho chỗ cần phán đoán**, không phải chỗ nối ống nước.

## Log như một đồ thị lớn (insight phụ)
Khi nhìn toàn bộ lượt chạy như một đồ thị, bạn phát hiện:
- **Stable prefix** → tận dụng prompt cache.
- Bước đủ deterministic → **memoize**.
- Sub-task → route xuống model nhỏ hơn.
- Vòng lặp **đang đốt tiền** vì lặp lại cùng dead end.

## Liên quan
- [[graph-engineering]] — khái niệm tổng
- [[agent-workflow-topology]] — node/edge/verifier gate
- [[graph-engineering-claude-14-buoc]] — nguồn
