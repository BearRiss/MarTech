---
type: claim
id: CLM-0005
status: proposed
statement: "Single-agent được cấu hình tốt có thể match hoặc vượt multi-agent trên 64% task benchmark khi cùng tool (Princeton NLP)"
topic: ai/agent/architecture
tags: [ai/agent/architecture, claim/proposed]
findings: [FND-0013]
sources: [SRC-0002]
independent_sources: 1
confidence: medium
created: 2026-08-12
updated: 2026-08-12
verified:
superseded_by:
last_checked: 2026-08-12
---

# CLM-0005: Single-agent tốt có thể match multi-agent 64% task

## Phát biểu
Một single agent được cấu hình tốt có thể match hoặc vượt multi-agent trên 64% task benchmark khi được cung cấp cùng tool — multi-agent chỉ thêm ~2.1% accuracy nhưng tốn gấp đôi chi phí và 10-30 lần latency (theo Princeton NLP).

## Bằng chứng ủng hộ
- **FND-0013** (SRC-0002, L28): "Dữ liệu Princeton NLP cho biết một agent đơn được cấu hình tốt match hoặc vượt multi-agent trên 64% task benchmark khi được cung cấp cùng tool."

## Bằng chứng phản bác
- Không phản bác trực tiếp, nhưng việc 36% task còn lại multi-agent vượt có thể là những task phức tạp nhất — cần hiểu rõ đặc điểm task trước khi chọn.

## Điều kiện áp dụng & giới hạn
- Kết luận chỉ áp dụng khi single agent và multi agent đều được cung cấp **cùng tool**. Nếu multi agent có tool variety, lợi thế có thể thay đổi.

## Cần gì để lên verified
- ≥2 nguồn độc lập ủng hộ + BOSS gõ "Duyệt".
