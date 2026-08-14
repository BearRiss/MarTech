---
type: claim
id: CLM-0006
status: proposed
statement: "4 nguyên tắc Karpathy (CLAUDE.md) cải thiện coding accuracy từ 65% lên 94% — nhưng là tín hiệu định hướng, chưa phải benchmark cứng"
topic: ai/agent/prompting
tags: [ai/agent/prompting, claim/proposed]
findings: [FND-0015, FND-0016]
sources: [SRC-0003]
independent_sources: 1
confidence: low
created: 2026-08-12
updated: 2026-08-12
verified:
superseded_by:
last_checked: 2026-08-12
---

# CLM-0006: 4 nguyên tắc Karpathy — 65% → 94% (tín hiệu, chưa benchmark)

## Phát biểu
4 nguyên tắc trong file CLAUDE.md của Forrest Chang (inspired by Karpathy) được báo cáo cải thiện coding accuracy từ 65% lên 94% — tuy nhiên **methodology chưa được công bố đầy đủ**, nên chỉ nên coi là tín hiệu định hướng, chưa phải benchmark có thể kiểm chứng độc lập.

## Bằng chứng ủng hộ
- **FND-0015** (SRC-0003, L81): File này do Forrest Chang viết, không phải Karpathy — tên repo là marketing decision.
- **FND-0016** (SRC-0003, L55): "Một số nguồn báo cáo rằng 4 nguyên tắc này cải thiện coding accuracy từ 65% lên 94% - tuy nhiên methodology chưa được công bố đầy đủ."

## Bằng chứng phản bác
- Đã ghi rõ ngay trong source: số 65%→94% **thiếu methodology**, nên chính tác giả bài cũng khuyến nghị coi là tín hiệu định hướng.

## Điều kiện áp dụng & giới hạn
- Áp dụng như **best practice heuristic** cho prompting AI agent, không dùng làm benchmark định lượng.

## Cần gì để lên verified
- Tìm benchmark độc lập tái tạo số 65%→94% có methodology rõ ràng + BOSS gõ "Duyệt".
