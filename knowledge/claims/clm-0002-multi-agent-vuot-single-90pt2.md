---
type: claim
id: CLM-0002
status: proposed
statement: "Multi-agent research system của Anthropic vượt single-agent Claude Opus 4 tới 90.2% trên internal evaluation"
topic: ai/agent/deep-research
tags: [ai/agent/deep-research, claim/proposed]
findings: [FND-0010, FND-0011]
sources: [SRC-0006, SRC-0008]
independent_sources: 1
confidence: medium
created: 2026-08-12
updated: 2026-08-12
verified:
superseded_by:
last_checked: 2026-08-12
---

# CLM-0002: Multi-agent vượt single-agent 90.2% (Anthropic)

## Phát biểu
Multi-agent system của Anthropic (Claude Opus 4 orchestrator + Sonnet 4 sub-agents) vượt single-agent Claude Opus 4 một mình **90.2%** trên internal research evaluation (BrowseComp-style).

> ⚠️ **Lưu ý trung thực (theo luật độc lập §20):** số 90.2% xuất hiện ở **nhiều bài**, nhưng tất cả đều do **Donnie Chu** viết và **đều dẫn về cùng 1 nguồn gốc Anthropic Engineering**. Theo luật độc lập nguồn, các bài này **KHÔNG được tính là nguồn độc lập với nhau** → hiện tại claim này chỉ có **1 nguồn độc lập thật** trỏ tới. Vì vậy nó ở `proposed`, chưa đủ lên `supported`.

## Bằng chứng ủng hộ
- **FND-0010** (SRC-0006, "Giải mã Multi-Agent AI"): "multi-agent (Claude Opus 4 orchestrator + Sonnet 4 sub-agents) vượt trội single-agent 90.2%"
- **FND-0011** (SRC-0008, "Kiến trúc Agentic AI Mental Model"): "Hệ thống Claude Opus 4 (orchestrator) + Claude Sonnet 4 (subagents) vượt trội 90.2%"

## Bằng chứng phản bác
- Chưa tìm thấy phản bác trực tiếp. Lưu ý: 90.2% là **internal eval của Anthropic**, không phải benchmark độc lập công khai → mức độ tin cậy bị giới hạn.

## Điều kiện áp dụng & giới hạn
- Kết quả từ **internal research evaluation** của Anthropic, chưa độc lập tái kiểm chứng.
- Chỉ áp dụng cho bài toán **nghiên cứu mở**, cần khám phá nhiều hướng độc lập — không khái quát hóa cho mọi task.

## Cần gì để lên verified
- **1 nguồn độc lập thật nữa** (khác Donnie; ví dụ bản gốc Anthropic Engineering, paper, hoặc benchmark độc lập) **VÀ** BOSS gõ "Duyệt".
- 💡 **Đề xuất của Ana (theo BOSS cho phép):** nếu BOSS thấy số 90.2% hữu ích, Ana có thể ingest **nguồn gốc Anthropic** (`anthropic.com/engineering/multi-agent-research-system`) vào `raw/research/` để tạo nguồn độc lập thứ 2 → đủ điều kiện nâng `supported`, rồi BOSS duyệt.