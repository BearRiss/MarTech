---
type: source
tags: [ai, ai/agent, ai/agent/workflow, agent, agentic, workflow, graph, optimization, claude]
created: 2026-08-12
updated: 2026-08-12
sources: [raw/articles/Graph Engineering với Claude 14 bước để biến một agent chạy hàng dọc thành cả một hệ thống biết phân nhánh.md]
verified:
---

# Source: Graph Engineering với Claude — 14 bước

> **Nguồn gốc (dẫn chứng cụ thể):**
> - **Tác giả:** Donnie Chu
> - **Đăng:** 2026-08-10 tại [donniechu.com/posts/graph-engineering-claude-14-buoc](https://www.donniechu.com/posts/graph-engineering-claude-14-buoc)
> - **Bài gốc trên X:** [@0xCodez](https://x.com/0xCodez/status/2079165300625330317)
> - **Bản mirror Substack:** [movez.substack.com](https://movez.substack.com/p/graph-engineering-with-claude-14)
> - **Bản tóm lược LinkedIn:** [LinkedIn](https://www.linkedin.com/pulse/graph-engineering-claude-14-step-roadmap-from-0-architect-kumar-wkxpe)
> **Ngày ingest:** 2026-08-12

## Tóm tắt
Graph engineering không phải model mới — mà là cách nhìn workflow của agent như một **đồ thị công việc**: node làm việc, edge mang dữ liệu, chỉ bước thực sự phụ thuộc nhau mới phải chờ nhau. 14 bước giúp biến một agent chạy tuyến tính (A→B→C→D) thành hệ thống phân nhánh, song song, có verifier, rẻ và bền hơn.

## Key takeaways
1. **Vấn đề nằm ở topology**, không chỉ ở prompt/loop. Ép nhiều bước độc lập vào một context duy nhất = tự tạo cổ chai.
2. **Node có contract** (input/output bounded, khóa bằng schema); **edge là contract dữ liệu** (B tiêu thụ shape do A sinh ra).
3. **Fan-out bằng `parallel()`** các tác vụ độc lập; **fan-in ở barrier** đúng chỗ. Hình **kim cương** (split→work→merge) là topology phổ biến nhất.
4. **Route ở edge bằng code** (runtime condition) — judgment dùng model, nhưng routing sống trong code cho ổn định.
5. **Đặt verifier trên edge** trước synthesis (adversarial verify, judge panel, multi-lens).
6. **Model tiering theo node** — node rẻ (extract/classify/format) dùng model rẻ; merge/adjudication mới giữ model mạnh.
7. **Tách reasoning / plumbing / verification** — flatten, dedupe, filter, route là **việc của code**, không cần agent → giảm token + dễ debug.
8. **KHÔNG phải task nào cũng cần graph** — task nhỏ không branch, không verify nhu cầu → graph chỉ là complexity tax.

## Các trang đã tạo/cập nhật do ingest này
- Tạo [[graph-engineering]] (concept)
- Tạo [[agent-workflow-topology]] (concept)
- Tạo [[reasoning-plumbing-verification]] (concept)
