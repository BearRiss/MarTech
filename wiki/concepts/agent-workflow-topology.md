---
type: concept
tags: [ai, ai/agent, ai/agent/workflow, agent, workflow, topology, parallel, verifier]
created: 2026-08-12
updated: 2026-08-12
sources: [wiki/sources/graph-engineering-claude-14-buoc.md]
verified:
---

# Agent Workflow Topology

**Topology** (hình dạng đồ thị) của một agent workflow quyết định hệ thống chạy rộng hay hẹp, đắt hay rẻ, ổn định hay mong manh. Trọng tâm: các khối xây dựng node/edge và các pattern điều phối.

## Các khối xây dựng
- **Node** — đơn vị công việc; có **contract** (input/output bounded, khóa bằng schema).
- **Edge** — mang dữ liệu giữa các node; là **contract dữ liệu** ("B tiêu thụ shape do A sinh ra"), không phải "B đến sau A".
- **Dependency** — chỉ tồn tại khi output bước trước thực sự vào input bước sau.

## Các pattern điều phối (pattern chính trong 14 bước)
| Pattern | Vai trò |
|---|---|
| **Fan-out (parallel)** | Chạy tác vụ độc lập cùng lúc — nơi graph thắng loop về thời gian |
| **Fan-in (barrier)** | Hội tụ kết quả khi bước sau cần toàn bộ (dedupe, rank, quyết định dừng sớm) |
| **Kim cương** | Split → work → merge (fan-out → reduce → synthesize); topology phổ biến nhất, nền của research/code review/audit/market scan |
| **Route (runtime edge)** | Node phân loại (vd độ rủi ro) → code quyết định nhánh; routing sống trong code cho ổn định |
| **Verifier gate** | Lớp phản biện/chấm điểm trên edge, trước synthesis |
| **Cycle hội tụ** | Vòng lặp discovery có quy tắc stop (loop-until-dry) + dedupe theo toàn bộ đã thấy |
| **Cô lập node** | Worktree/sandbox để node fail không lan, agent không dẫm file nhau |

## Con người hay model — ai chịu trách nhiệm
- **Routing** → data/code quyết định (ổn định, deterministic).
- **Judgment/merge/adjudication** → model mạnh.
- **Extraction/classification/formatting** → model rẻ.

## Liên quan
- [[graph-engineering]] — khái niệm tổng + 14 bước
- [[reasoning-plumbing-verification]] — tách loại công việc
- [[graph-engineering-claude-14-buoc]] — nguồn
