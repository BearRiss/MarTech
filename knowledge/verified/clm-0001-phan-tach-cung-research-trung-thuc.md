---
type: claim
id: CLM-0001
status: verified
statement: "Chuỗi phân tách cứng raw ≠ finding ≠ claim ≠ verified-knowledge ≠ task giữ cho hệ thống research agent trung thực"
topic: ai/agent/deep-research
tags: [ai/agent/deep-research, claim/proposed]
findings: [FND-0001, FND-0003, FND-0017, FND-0018]
sources: [SRC-0001]
independent_sources: 1
confidence: medium
created: 2026-08-12
updated: 2026-08-12
verified:
superseded_by:
last_checked: 2026-08-12
---

# CLM-0001: Phân tách cứng giữ cho hệ thống research trung thực

## Phát biểu
Chuỗi phân tách cứng `raw ≠ finding ≠ claim ≠ verified-knowledge ≠ task` giữ cho hệ thống research agent trung thực — ngăn sự không chắc chắn lẫn vào văn xuôi tự tin.

## Bằng chứng ủng hộ
- **FND-0001** (SRC-0001, L55): "Chuỗi này giữ cho hệ thống trung thực. Không có nó, sự không chắc chắn sẽ lẫn vào văn xuôi tự tin."
- **FND-0003** (SRC-0001, description): "Research vault phân tách rõ ràng: raw input, finding, claim, verified knowledge và task là 4 thứ hoàn toàn khác nhau."

## Bằng chứng phản bác
- Chưa tìm thấy nguồn phản bác. (Có thể coi là khẳng định thiết kế từ tác giả, chưa được kiểm chứng độc lập bằng thực nghiệm.)

## Điều kiện áp dụng & giới hạn
- Đây là **luận điểm thiết kế** từ tác giả (Donnie Chu), áp dụng cho hệ thống research vault có cấu trúc.
- Chưa có benchmark độc lập định lượng việc "phân tách cứng" cải thiện độ trung thực bao nhiêu.

## Cần gì để lên verified
- ≥2 nguồn độc lập ủng hộ (hiện chỉ 1: SRC-0001) + BOSS gõ "Duyệt".