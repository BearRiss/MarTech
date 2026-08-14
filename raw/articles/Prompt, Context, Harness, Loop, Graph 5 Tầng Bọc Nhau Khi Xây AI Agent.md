---
title: "Prompt, Context, Harness, Loop, Graph: 5 Tầng Bọc Nhau Khi Xây AI Agent"
source: "https://www.donniechu.com/posts/prompt-context-harness-loop-graph-5-tang-ai-agent"
author:
  - "[[Donnie Chu]]"
published: 2026-08-03
created: 2026-08-13
description: "Trọng tâm AI đã dịch chuyển khỏi mô hình nền tảng. Một agent đơn tiêu tốn token gấp 4 lần chat thường; hệ đa agent tiêu thụ gấp 15 lần. Việc tinh chỉnh harness giúp tăng điểm benchmark từ 52.8% lên 66.5% mà không cần thay mô hình."
tags:
  - "clippings"
---
## TL;DR

AI agent không chỉ là một mô hình ngôn ngữ. Để xây dựng hệ thống tự động đáng tin cậy, kỹ sư cần kiểm soát năm tầng bọc lồng nhau: **Prompt Engineering** (lời nhắc), **Context Engineering** (cửa sổ ngữ cảnh), **Harness Engineering** (bộ khung thực thi), **Loop Engineering** (vòng lặp tự hành) và **Graph Engineering** (điều phối đa tác tử). Mỗi tầng có một đơn vị công việc riêng. Tinh chỉnh harness có thể nâng điểm benchmark từ 52,8% lên 66,5% mà không cần đổi mô hình. Một agent đơn tiêu tốn token gấp 4 lần chat thường, trong khi hệ đa agent tiêu thụ gấp 15 lần. Hãy xây dựng từ dưới lên: harness vững, loop chặt, chỉ thêm graph khi thực sự cần.

## Từ Prompt đến Graph: Hành trình của các tầng kỹ thuật

Trung tâm của AI đã dịch chuyển khỏi mô hình nền tảng. Mỗi bước tiến đều được đặt tên và xếp chồng lên nhau. Theo Avi Chawla, người sáng lập Daily Dose of Data Science, trong tweet ngày 25/07/2026 và bài viết chuyên sâu "Graph Engineering Clearly Explained!" (27/07/2026), năm tầng này không thay thế mà bọc lẫn nhau:

- **Prompt Engineering** (đơn vị: một đầu vào): Lời nhắc mang toàn bộ chỉ dẫn, vai trò, ví dụ, định dạng đầu ra. Mô hình không nhớ gì trước cuộc gọi này.
- **Context Engineering** (đơn vị: những gì nằm trong cửa sổ): Quản lý token hữu hạn: giữ lại thông tin quan trọng, nén dữ liệu, loại bỏ nhiễu. Kỹ năng chính là biết vứt bỏ thứ không cần.
- **Harness Engineering** (đơn vị: một lần chạy qua bộ máy): Lớp code bao quanh mô hình, thu thập ngữ cảnh, gọi công cụ hoặc tác tử con, và xác minh kết quả. Bước xác minh (verify) chính là ranh giới giữa gọi API và chạy agent.
- **Loop Engineering** (đơn vị: toàn bộ lượt chạy): Vòng lặp tự quyết định có chạy lại bộ máy hay không. Nó cần mục tiêu rõ ràng, giới hạn lặp, ngân sách, và điều kiện dừng được kiểm tra tự động.
- **Graph Engineering** (đơn vị: toàn bộ công việc): Điều phối nhiều vòng lặp cùng hoạt động, xác định nút nào chạy khi nào, song song hay tuần tự, và ai kiểm tra ai.
![Sơ đồ năm tầng](https://blue-sky-ideas.mated.dev/uploads/1785751971746-cd1bc4475c0b9033.webp)

Sơ đồ năm tầng prompt, context, harness, loop, graph cùng đơn vị công việc của từng tầng.

Các tầng này cấu thành lẫn nhau: một graph được tạo từ các loop; mỗi loop cần harness tốt; mỗi lần gọi harness là một bài toán context; mỗi context lại chứa prompt. Khi gỡ lỗi, hãy tìm tầng mà đơn vị công việc bị hỏng, thay vì đổ lỗi cho prompt.

## Bên trong Harness: Guides và Sensors

Công thức nổi tiếng được Birgitta Böckeler (Thoughtworks) phổ biến vào tháng 4/2026: **Agent = Model + Harness**. Harness bao gồm mọi thứ ngoài mô hình: chỉ dẫn, tài liệu, công cụ, quyền hạn, điều phối, bộ nhớ và cảm biến. Böckeler chia harness ngoài thành hai trụ cột: **Guides** (hướng dẫn) – kiểm soát feedforward, định hướng tác tử trước khi hành động; và **Sensors** (cảm biến) – kiểm soát phản hồi, quan sát kết quả và đưa ra tín hiệu sửa lỗi có thể hành động.

![Chi tiết bốn tầng](https://blue-sky-ideas.mated.dev/uploads/1785751972497-b9715862ff0b29ff.webp)

Chi tiết bốn tầng prompt, context, harness, loop: inputs, curator, gather, verifier và phanh dừng vòng lặp.

Mỗi loại kiểm soát có thể là **tính toán (computational)** – nhanh, rẻ, tất định (ví dụ: linter, test) – hoặc **suy luận (inferential)** – chậm, tốn kém, xác suất (LLM-as-judge). Quy tắc thực dụng: bất cứ khi nào có thể dùng kiểm soát tính toán, đừng dùng suy luận.

Bước xác minh (verify) trong harness là yếu tố cốt lõi: không có nó, bạn chỉ đang gọi API, chưa thực sự chạy agent. Để tránh việc agent tuyên bố "xong" trong khi chất lượng chỉ đạt 30%, hãy áp dụng **pass-state gating**: không cho phép chuyển sang bước tiếp cho đến khi tất cả kiểm tra (test, lint, kiểm tra trích dẫn, …) đều xanh. "Hoàn thành" không phải là một tính từ mà là kết quả của các xác minh.

## Từ Loop đến Graph: Khi nào là quá mức?

Loop engineering thay thế con người khỏi việc tự tay nhắc từng lượt. Peter Steinberger (OpenClaw) nói: "Bạn không nên prompt coding agent nữa, hãy thiết kế các vòng lặp thay bạn prompt." Boris Cherny (Anthropic) cũng chia sẻ: "Công việc của tôi là viết các vòng lặp." Một loop cần năm thành phần: Automations (lịch trình), Worktrees (cách ly song song), Skills (tri thức dự án trong SKILL.md), Plugins/Connectors (MCP), Sub-agents (phân tách người viết - người kiểm), và State (bộ nhớ ngoài cuộc hội thoại, lưu trên đĩa).

Graph engineering xuất hiện vào tháng 7/2026 khi cộng đồng bàn luận về việc phối hợp nhiều agent. Một graph đa tác tử vận hành hai biểu đồ cùng lúc: **org graph** (bền vững, trả lời ai sở hữu nhiệm vụ nào) và **work graph** (tạm thời, trả lời nút tác vụ nào đang chạy). Một loop đơn thực chất là graph một nút với cạnh trỏ về chính nó. Đừng vội thêm graph: hầu hết ứng dụng không cần hệ đa tác tử. Một agent với prompt tốt và công cụ chất lượng đã xử lý được 80% trường hợp.

![Biểu đồ so sánh](https://blue-sky-ideas.mated.dev/uploads/1785751973034-83b4bded58fccc71.webp) ![Biểu đồ chi phí](https://blue-sky-ideas.mated.dev/uploads/1785751973471-7ad3e3784691dc0b.webp)

Chỉ chuyển sang graph khi công việc thực sự phân tách thành các chuyên môn riêng, yêu cầu thực thi song song, cần mô hình khác nhau cho từng bước, hoặc cần cách ly lỗi và định tuyến có thể kiểm toán. Nếu không, hãy ở lại với loop.

## Những con số biết nói và bài học thực tiễn

- **Hiệu suất context**: Trên tác vụ hỏi đáp đa tài liệu với 20 tài liệu, độ chính xác của LLM giảm hơn 30% khi tài liệu đích nằm giữa cửa sổ ngữ cảnh thay vì đầu hoặc cuối.
- **Sandbox giảm phiền**: Triển khai sandbox OS-level (bubblewrap, proxy) giúp giảm 84% yêu cầu cấp phép thủ công trong Claude Code.
- **Tinh chỉnh harness**: Tái cấu trúc system prompt, thêm middleware và self-verification đã nâng điểm GPT-5.2-Codex trên Terminal-Bench 2.0 từ 52,8% lên 66,5%.
- **Tiết kiệm KV-cache**: Token được cache trên Claude Sonnet có giá $0.30/MTok, rẻ hơn 10 lần so với token không cache ($3.00/MTok). Duy trì prefix prompt ổn định và append-only.
- **Token tax**: Một agent đơn tốn gấp 4 lần token so với chat; hệ đa agent tốn gấp 15 lần. Token chi tiêu giải thích 80% phương sai hiệu suất.

## Hướng đi tiếp theo và những điều cần theo dõi

Các xu hướng đáng chú ý trong thời gian tới:

- **Work-graph mutation**: Khả năng sinh nút động dưới ràng buộc của org graph ổn định, quản lý việc kế thừa ngữ cảnh và dọn dẹp tác dụng phụ khi hủy tác vụ.
- **Hội tụ topo tường minh và nổi lên**: Ghi nhận luồng thực thi thực tế, nâng lên thành graph và biên dịch lại để tối ưu hóa và gỡ lỗi.
- **Đa cỡ hạt**: Graph lồng nhau với nút có thể là graph con, đòi hỏi ngữ nghĩa về trạng thái, chi phí và lỗi xuyên suốt.
- **Tự động tối ưu graph**: AutoML cho graph, tìm kiếm cấu trúc và prompt tối ưu qua Monte Carlo Tree Search hoặc textual gradient.
- **Bảo mật chuỗi cung ứng**: Chữ ký mật mã cho định nghĩa công cụ (ETDI), chống tấn công "slopsquatting" (mô hình ảo giác tên gói với tỉ lệ 21,7%), và tăng cường giao thức như SAFEFLOW.

## Kết luận

Xây dựng AI agent không phải là cuộc đua chọn mô hình mới nhất. Lợi thế cạnh tranh nằm ở harness – bộ khung bao quanh mô hình. Hãy bắt đầu từ một loop đơn với phanh dừng và cơ chế xác minh thực sự, sau đó chỉ thêm graph khi bài toán thực sự yêu cầu. Một graph của những loop yếu chỉ là thất bại phân tán. Tương lai thuộc về những kỹ sư biết thiết kế hệ thống từ dưới lên, mỗi tầng được kiểm soát chặt chẽ và đo đếm được.

[via Tweet](https://x.com/_avichawla/status/2082744897246044232) [Graph Engineering Clearly Explained](https://blog.dailydoseofds.com/p/graph-engineering-clearly-explained), [MarkTechPost](https://www.marktechpost.com/2026/07/29/prompt-engineering-vs-loop-engineering-vs-graph-engineering/), [Data Science Dojo](https://datasciencedojo.com/blog/graph-engineering-frameworks/), [TrueFoundry](https://www.truefoundry.com/blog/graph-engineering-enterprise-guide), [AddyOsmani](https://addyosmani.com/blog/loop-engineering/), [Kilo](https://kilo.ai/articles/what-is-loop-engineering), [PE Collective](https://pecollective.com/blog/ai-agent-frameworks-compared/), [Beyond the Platforms](https://beyondtheplatforms.com/2026/05/07/context-engineering-vs-prompt-engineering/), [Scrum Manager](https://scrummanager.com/skillarena/docs/11/Guia-harness-engineering.en.pdf), [arXiv](https://arxiv.org/pdf/2607.27578).