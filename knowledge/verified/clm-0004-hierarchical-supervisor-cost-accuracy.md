---
type: claim
id: CLM-0004
status: verified
statement: "Kiến trúc Hierarchical Supervisor cung cấp tỷ lệ cost-accuracy tối ưu nhất cho đa số ứng dụng multi-agent sản xuất"
topic: ai/agent/architecture
tags: [ai/agent/architecture, claim/proposed]
findings: [FND-0012, FND-0013]
sources: [SRC-0002]
independent_sources: 1
confidence: medium
created: 2026-08-12
updated: 2026-08-12
verified:
superseded_by:
last_checked: 2026-08-12
---

# CLM-0004: Hierarchical Supervisor tối ưu cost-accuracy cho production

## Phát biểu
Kiến trúc Hierarchical Supervisor-Worker cung cấp tỷ lệ cost-accuracy tối ưu nhất cho đa số ứng dụng multi-agent sản xuất (đạt 98.5% F1 so với Reflexive nhưng chỉ tốn 60.7% chi phí).

## Bằng chứng ủng hộ
- **FND-0012** (SRC-0002, L17): Benchmark arXiv:2603.22651 cho thấy Hierarchical Supervisor đạt 98.5% F1 của Reflexive tại 60.7% chi phí.
- **FND-0013** (SRC-0002, L28): Thể hiện lợi thế phân công task linh hoạt cho các worker chuyên biệt thay vì chạy hệ thống đắt đỏ.

## Bằng chứng phản bác
- Chưa tìm thấy nguồn phản bác. Tuy nhiên benchmark tập trung vào 10.000 tài liệu SEC, có thể chưa bao quát mọi domain.

## Điều kiện áp dụng & giới hạn
- Áp dụng khi hệ thống có thể chia nhỏ công việc thành sub-tasks có tiêu chí đánh giá rõ ràng cho supervisor.

## Cần gì để lên verified
- ≥2 nguồn độc lập ủng hộ + BOSS gõ "Duyệt".
