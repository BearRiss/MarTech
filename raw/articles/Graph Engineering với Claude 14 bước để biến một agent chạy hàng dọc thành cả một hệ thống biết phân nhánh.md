---
title: "Graph Engineering với Claude: 14 bước để biến một agent chạy hàng dọc thành cả một hệ thống biết phân nhánh"
source: "https://www.donniechu.com/posts/graph-engineering-claude-14-buoc?back=%2Fposts"
author:
  - "[[Donnie Chu]]"
published: 2026-08-10
created: 2026-08-12
description: "Bài thread đang được chia sẻ rộng về Graph Engineering đưa ra một ý khá đơn giản nhưng mạnh: đa số agent nhiều bước vẫn đang bị viết như một hàng chờ tuyến tính. Khi tách công việc thành node, biến dependency thành edge dữ liệu, thêm parallel, verifier, model tiering và routing, bạn không chỉ làm agent \"thông minh hơn\" mà còn làm workflow rẻ hơn, nhanh hơn và bền hơn."
tags:
  - "clippings"
---
## TL;DR

- **Graph engineering** không phải một model mới. Nó là cách nhìn workflow của agent như một **đồ thị công việc**: node làm việc, edge mang dữ liệu, và chỉ những bước thực sự phụ thuộc nhau mới phải chờ nhau.
- Roadmap 14 bước trong thread gốc xoay quanh vài đòn chính: **schema hóa đầu ra**, **fan-out bằng parallel()**, **fan-in ở barrier đúng chỗ**, **thêm verifier**, **tách state khỏi execution** và **định tuyến model theo từng node**.
- Điểm đáng giá nhất không phải buzzword. Nó là việc bạn nhìn ra phần nào cần model, phần nào chỉ là plumbing bằng code, và phần nào phải được kiểm chứng trước khi đi tiếp.
- Nhưng không phải task nào cũng cần graph. Nếu việc không có độ rộng, không có branch, không có verification pressure, thì một loop gọn vẫn là lựa chọn đúng.
![Tổng quan 14 bước của Graph Engineering](https://blue-sky-ideas.mated.dev/uploads/1786343217710-1072dbb638246fe5.webp)

Bản overview gom toàn bộ roadmap vào một khung: từ graph topology tới schema, memory và routing.

## Vì sao ý tưởng này được chú ý?

Phần lớn agent nhiều bước hiện nay vẫn được viết theo kiểu: làm A, rồi B, rồi C, rồi D. Nó chạy được, nhưng rất dễ nghẽn. Một bước chậm sẽ kéo cả chuỗi chậm theo. Một bước lỗi có thể làm hỏng toàn bộ lượt chạy. Và tệ hơn, nhiều bước trong chuỗi đó thực ra không hề cần chờ nhau.

Thesis của bài thread rất rõ: **vấn đề không chỉ nằm ở prompt hay loop, mà nằm ở hình dạng của công việc**. Nếu công việc có thể tách thành nhiều node độc lập, có thể route theo điều kiện, có thể verify trước khi merge, thì ép tất cả vào một đầu context duy nhất là đang tự tạo cổ chai.

Trong framing này, prompt chỉ là câu lệnh cho một node. Loop chỉ là một dạng chu trình. Còn cái quyết định hệ thống chạy rộng hay hẹp, đắt hay rẻ, ổn định hay mong manh, chính là topology của graph.

## 14 bước trong roadmap nói gì?

1. **Node là job, edge là dữ liệu.** Chỉ gọi là dependency khi đầu ra của bước trước thật sự đi vào đầu vào của bước sau. Nếu không có dữ liệu chảy qua, bạn không có edge, bạn chỉ có thói quen viết theo hàng.
2. **Script tuyến tính chỉ là một đồ thị suy biến.** Chuỗi A → B → C → D là graph hẹp nhất có thể. Nó đúng nhưng giòn, vì không có độ rộng, không có khả năng tách việc, và mọi thứ đều phải chờ mắt xích chậm nhất.
3. **Mỗi node phải có contract.** Input bounded, output bounded, đúng một việc. Trong Claude-style workflow, contract này nên được khóa bằng schema để node trả về dữ liệu có shape rõ ràng thay vì free text khó dùng lại.
4. **Edge cũng là contract dữ liệu.** Edge không phải là “B đến sau A”, mà là “B tiêu thụ shape do A sinh ra”. Cách nghĩ này khiến node có thể thay thế cho nhau miễn shape giữ nguyên.
5. **Fan-out bằng parallel().** Khi nhiều nguồn, nhiều file, nhiều route hay nhiều giả thuyết là độc lập, hãy chạy chúng cùng lúc. Đây là nơi graph bắt đầu thắng loop về wall-clock time.
6. **Fan-in ở barrier.** Chỉ dựng một điểm hội tụ khi bước sau thực sự cần nhìn toàn bộ kết quả cùng lúc, ví dụ dedupe, rank hoặc quyết định có nên dừng sớm hay không.
7. **Hình kim cương là topology làm việc phổ biến nhất.** Split → work → merge, hay fan-out → reduce → synthesize. Đây là skeleton nằm dưới research, code review, audit và market scan.
8. **Route ở edge bằng điều kiện runtime.** Một node có thể phân loại độ rủi ro, rồi code sẽ quyết định đi nhánh audit đầy đủ hay nhánh quick pass. Judgment có thể dùng model, nhưng routing nên sống trong code để hành vi ổn định.
9. **Đặt verifier trên edge.** Kết quả không nên đi thẳng sang synthesis. Hãy cho nó đi qua một lớp cố bác bỏ, phản biện hoặc chấm điểm. Adversarial verify, judge panel và multi-lens review là các pattern nổi bật.
10. **Cô lập node để lỗi không lan toàn graph.** Một node fail không nên làm sập cả batch. Với các tác vụ ghi song song, cần isolation kiểu worktree hoặc sandbox để agent không dẫm file của nhau.
11. **Cho phép cycle, nhưng phải hội tụ.** Có những bài toán discovery không biết kích thước từ đầu. Khi đó loop hợp lệ, nhưng phải có quy tắc stop rõ ràng như loop-until-dry và dedupe theo toàn bộ những gì đã thấy, không chỉ những gì đã được xác nhận.
12. **Tier model theo từng node.** Không phải node nào cũng cần model đắt nhất. Những bước extraction, classification, formatting có thể route xuống model rẻ hơn; chỉ merge hay adjudication mới giữ model mạnh.
13. **Topology quyết định chi phí và độ trễ.** Barrier đẹp về mặt cấu trúc nhưng đắt về mặt thời gian. Nếu không cần toàn bộ kết quả cùng lúc, pipeline thường tốt hơn parallel kèm fan-in kiểu chờ cả cụm.
14. **Để Claude tự vẽ graph khi cần.** Với dynamic workflows, bạn mô tả objective, còn hệ thống sinh orchestration script, fan-out subagent, verify và synthesize theo từng run. Đây là bước chuyển từ graph vẽ tay sang graph tự route.

## Điểm đáng giá thật sự không nằm ở buzzword

Điều hay nhất của roadmap này là nó ép bạn tách ba thứ thường bị trộn lẫn: **reasoning**, **plumbing** và **verification**. Nhiều team đang dùng model cho cả ba, nên trả tiền cho những việc code thuần có thể làm deterministic và tức thì.

Ví dụ, flatten, dedupe, filter hay route theo nhánh không cần một agent mới. Đó là công việc của edge bằng JavaScript hoặc Python. Khi nhận ra điều này, bạn không chỉ giảm token mà còn làm hệ thống dễ debug hơn. Agent nên được dành cho chỗ cần phán đoán, không phải chỗ nối ống nước.

Thread cũng chạm đúng một thực tế khác: **logs của agent không nên chỉ để đọc khi có sự cố**. Khi bạn nhìn tất cả lượt chạy như một đồ thị lớn, bạn bắt đầu thấy được stable prefix để tận dụng prompt cache, những bước đủ deterministic để memoize, những sub-task có thể route xuống model nhỏ hơn, và những vòng lặp đang đốt tiền vì cứ lặp lại cùng một dead end.

## Claude Code làm cho cách nghĩ này thực dụng hơn

Phần framing gắn với Claude Code là chỗ khiến bài viết lan nhanh. Ý chính là orchestration không nhất thiết phải sống trong một cuộc hội thoại dài dằng dặc. Nó có thể sống trong một script, nơi subagent được spawn theo node, schema khóa output, và control flow được viết bằng code thay vì phó mặc cho model tự ứng biến.

Điều đó mở ra một cách làm rất khác cho coding agent: thay vì nhồi toàn bộ repo, toàn bộ mục tiêu và toàn bộ logic kiểm tra vào một context window, bạn để nhiều đầu context nhỏ hơn xử lý từng phần việc, rồi chỉ kéo về những gì cần cho bước hội tụ tiếp theo.

Nói ngắn gọn, nếu loop engineering giúp một agent biết tự sửa sau mỗi vòng, thì graph engineering là lớp tiếp theo: **biết chia chiều rộng của công việc, biết chỗ nào nên song song, chỗ nào nên dừng lại để kiểm chứng, và chỗ nào chỉ nên là code**.

![Dynamic workflows trong Claude Code](https://blue-sky-ideas.mated.dev/uploads/1786343218059-b472f388e2cceb84.webp)

Ví dụ terminal shot cho thấy workflow được mô tả như một orchestration layer riêng, thay vì nhồi toàn bộ logic vào một phiên chat duy nhất.

## Khi nào không cần graph?

Bản thân các mirror của thread cũng nhấn mạnh một điều đáng giữ lại: **đa số task không cần graph**. Nếu bạn chỉ có một job nhỏ, input gọn, ít ambiguity, không cần nhiều nguồn, không có branch và cũng không cần một lớp verify nghiêm ngặt, thì graph chỉ là complexity tax.

Đây là chỗ nhiều người dễ đi sai. Họ nghe từ khóa mới, rồi cố biến mọi automation thành multi-agent graph. Kết quả thường là orchestration phình ra nhanh hơn giá trị thực nhận được. Một đường thẳng không phải lúc nào cũng tệ; nó chỉ tệ khi công việc thật ra có độ rộng mà bạn không khai thác.

## Nếu áp dụng ngay thì nên bắt đầu từ đâu?

Không cần nhảy thẳng lên một "fleet" agent. Cách bắt đầu hợp lý hơn là:

- Lấy một workflow đang chạy tuyến tính và hỏi từng mũi tên: *bước sau có thật sự đọc output của bước trước không?*
- Thêm schema cho các node thường xuyên được dùng lại.
- Parallel hóa những tác vụ độc lập rõ ràng như quét file, đọc nhiều nguồn hoặc review nhiều route.
- Đưa phần reduce, dedupe, filter, ranking thô về code trước khi nghĩ tới một agent mới.
- Chèn một verifier trước khi synthesis nếu bài toán có rủi ro sai cao.

Nếu làm được năm bước đó, bạn đã đi khá xa trên roadmap mà không cần biến codebase thành một nhà máy agent quá mức.

![Sơ đồ assembled graph với fan-out reduce verify synthesize](https://blue-sky-ideas.mated.dev/uploads/1786343218371-3e74d728e5807416.webp)

Một topology rất thực dụng: fan-out trên node rẻ, reduce bằng code, thêm verifier gate rồi mới synthesize bằng node mạnh hơn.

## Kết luận

Graph engineering không phải phép màu và cũng không thay thế mọi thứ trước đó. Nhưng nó đưa ra một câu hỏi đúng: **workflow của bạn có đang bị viết như một hàng chờ chỉ vì đó là cách con người quen gõ lệnh hay không?**

Nếu câu trả lời là có, roadmap 14 bước này rất đáng đọc vì nó giúp bạn nhìn agent theo kiến trúc thay vì theo prompt. Từ node contract, edge contract, parallel, barrier, verifier, cycle hội tụ, model tiering cho tới self-routing, điểm chung của tất cả là biến agent từ một đầu chat cố làm mọi thứ thành một hệ có shape rõ ràng và có thể tối ưu.

[via bài gốc trên X của @0xCodez](https://x.com/0xCodez/status/2079165300625330317), [một bản mirror đầy đủ trên Substack](https://movez.substack.com/p/graph-engineering-with-claude-14), [và bản tóm lược / chép lại trên LinkedIn](https://www.linkedin.com/pulse/graph-engineering-claude-14-step-roadmap-from-0-architect-kumar-wkxpe).