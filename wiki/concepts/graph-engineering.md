---
type: concept
tags: [ai, ai/agent, ai/agent/workflow, agent, agentic, workflow, graph, claude]
created: 2026-08-12
updated: 2026-08-12
sources: [wiki/sources/graph-engineering-claude-14-buoc.md]
verified:
---

# Graph Engineering

**Graph engineering** là cách nhìn workflow của một AI agent như một **đồ thị công việc**: node làm việc, edge mang dữ liệu, chỉ những bước thực sự phụ thuộc nhau mới phải chờ nhau. Mục tiêu: biến một agent chạy tuyến tính thành hệ thống phân nhánh, song song, có kiểm chứng — rẻ hơn, nhanh hơn, bền hơn.

## Tư tưởng cốt lõi
- **Vấn đề không chỉ ở prompt hay loop, mà ở hình dạng (topology) của công việc.**
- Prompt chỉ là câu lệnh cho một node; loop chỉ là một dạng chu trình; cái quyết định hệ thống chạy rộng/hẹp, đắt/rẻ, ổn định/mong manh chính là **topology của graph**.
- Nếu công việc tách được thành node độc lập, route theo điều kiện, verify trước merge → ép mọi thứ vào một context duy nhất là tự tạo cổ chai.

## 14 bước tóm lược
1. **Node = job, edge = dữ liệu** — chỉ gọi là dependency khi output bước trước vào input bước sau.
2. **Script tuyến tính chỉ là đồ thị suy biến** — đúng nhưng giòn, không có độ rộng, phải chờ mắt xích chậm nhất.
3. **Mỗi node có contract** — input/output bounded, khóa bằng schema (shape rõ ràng).
4. **Edge cũng là contract dữ liệu** — "B tiêu thụ shape do A sinh ra" → node thay thế được nhau miễn giữ shape.
5. **Fan-out bằng `parallel()`** — tác vụ độc lập chạy cùng lúc (thắng loop về wall-clock time).
6. **Fan-in ở barrier** — chỉ hội tụ khi bước sau cần toàn bộ kết quả (dedupe, rank, quyết định dừng sớm).
7. **Hình kim cương là topology phổ biến nhất** — split → work → merge (fan-out → reduce → synthesize); nền của research, code review, audit, market scan.
8. **Route ở edge bằng điều kiện runtime** — judgment có thể dùng model, nhưng routing sống trong code cho ổn định.
9. **Đặt verifier trên edge** — kết quả qua lớp phản biện/chấm điểm (adversarial verify, judge panel, multi-lens) trước synthesis.
10. **Cô lập node để lỗi không lan toàn graph** — worktree/sandbox cho tác vụ ghi song song.
11. **Cho phép cycle nhưng phải hội tụ** — loop-until-dry, dedupe theo toàn bộ những gì đã thấy.
12. **Model tiering theo node** — node rẻ dùng model rẻ; merge/adjudication giữ model mạnh.
13. **Topology quyết định chi phí & độ trễ** — barrier đẹp nhưng đắt; nếu không cần mọi kết quả cùng lúc, pipeline tốt hơn.
14. **Để agent tự vẽ graph khi cần** — mô tả objective, hệ thống sinh orchestration, fan-out, verify, synthesize (tự route).

## Khi nào KHÔNG cần
- Task nhỏ, input gọn, ít ambiguity, không nhiều nguồn, không branch, không cần verify nghiêm ngặt → **graph chỉ là complexity tax**.
- Một đường thẳng không tệ; nó tệ khi công việc có độ rộng mà bạn không khai thác.
- Tránh over-engineering: người ta nghe buzzword rồi biến mọi automation thành multi-agent graph — orchestration phình nhanh hơn giá trị.

## Cách bắt đầu thực dụng (5 bước)
1. Lấy workflow tuyến tính đang chạy, hỏi từng mũi tên: *bước sau có thực sự đọc output bước trước không?*
2. Thêm schema cho node dùng lại.
3. Parallel hóa tác vụ độc lập (quét file, đọc nhiều nguồn, review nhiều route).
4. Đưa reduce/dedupe/filter/ranking về code trước khi nghĩ tới agent mới.
5. Chèn verifier trước synthesis nếu bài toán rủi ro sai cao.

## Liên quan
- [[agent-workflow-topology]] — node/edge/parallel/barrier/verifier/model-tiering
- [[reasoning-plumbing-verification]] — tách 3 loại công việc
- [[graph-engineering-claude-14-buoc]] — nguồn đầy đủ
