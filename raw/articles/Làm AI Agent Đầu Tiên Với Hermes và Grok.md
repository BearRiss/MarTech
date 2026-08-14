---
title: "Làm AI Agent Đầu Tiên Với Hermes và Grok"
source: "https://www.donniechu.com/posts/lam-ai-agent-dau-tien-hermes-grok?back=%2Fsearch%3Fq%3DAI%2520Automation"
author:
  - "[[Donnie Chu]]"
published: 2026-05-19
created: 2026-08-13
description: "Hermes Agent - open-source AI agent của NousResearch - đạt 157k GitHub stars, hiện ở v0.14.0 với SuperGrok OAuth tích hợp. Agent không chỉ là chatbot: gồm 5 thành phần brain, tools, memory, rules, loop - chạy vòng perceive-reason-execute liên tục. Cài bằng 1 lệnh curl, kết nối Grok không cần API key riêng nếu có SuperGrok. Phù hợp nhất cho personal workflow, research automation, và daily briefing tự động qua Telegram."
tags:
  - "clippings"
---
## TL;DR

AI agent không phải là chatbot thông minh hơn - nó là một hệ thống chạy vòng perceive→reason→execute để hoàn thành mục tiêu bằng tools. Hermes Agent (NousResearch, 157k stars) là cách nhanh nhất để chạy agent cá nhân đầu tiên: 1 lệnh cài, kết nối Grok qua OAuth, viết vài dòng prompt là có research agent hoạt động thật.

## Từ chatbox đến worker

Jensen Huang tóm gọn thời đại agent trong một câu: *"Agents are able to perceive, reason, and execute plans."*

![Jensen Huang nói về kỷ nguyên agentic AI](https://blue-sky-ideas.mated.dev/uploads/1779187885289-30a422f1aedb967d.webp)

Chatbot trả lời rồi dừng. Agent nhận mục tiêu, đọc context, lên kế hoạch, dùng tools, kiểm tra kết quả, rồi tiếp tục - cho đến khi xong. Đó là sự khác biệt làm thay đổi mọi thứ.

Trước đây, mọi quy trình đều manual: mở app, click nút, copy kết quả, paste sang chỗ khác. Với agent, bạn mô tả kết quả cần đạt - agent lo phần còn lại. Jensen Huang ước tính kinh tế agentic sẽ đạt $1 nghìn tỷ và so sánh công ty thiếu kế hoạch AI agent như thiếu website năm 1998.

## 5 thành phần của một AI agent

Hầu hết người làm agent phức tạp hơn cần thiết. Ở mức cơ bản, mỗi agent có đúng 5 phần:

- **Brain (não):** Model AI - GPT, Claude, Grok, Llama, Gemini. Não hiểu task, suy luận, quyết định bước tiếp theo. Nhưng não một mình không đủ.
- **Tools (tay):** Browser, terminal, file, API, GitHub, email, calendar - không có tools, AI chỉ có thể giải thích, không thể hành động.
- **Memory (sổ tay):** Nhớ style, project, rules, lịch sử thành công/thất bại. Đây là lý do Hermes khác với chat thông thường - mỗi session không bắt đầu từ zero.
- **Rules (quy tắc):** Định nghĩa những gì agent được/không được làm, format output, khi nào hỏi thêm. Agent không có rules là chaos với bàn phím.
- **Loop (vòng lặp):** Hiểu mục tiêu → lên kế hoạch → hành động → quan sát → điều chỉnh → tiếp tục. Đây là thứ tạo nên "agentic" thật sự. *Perceive* là đọc những gì đang xảy ra. *Reason* là quyết định bước tiếp theo. *Execute* là dùng tools và hành động.

## Tại sao chọn Hermes?

Có 3 nhóm agent: hosted (ChatGPT, Claude, Cursor), framework để build từ đầu (LangGraph, CrewAI, AutoGen), và personal agent chạy out-of-box. Hermes thuộc nhóm thứ ba - không cần code, cài là dùng được.

<table><colgroup><col> <col> <col> <col> <col></colgroup><tbody><tr><th colspan="1" rowspan="1"><p>Tool</p></th><th colspan="1" rowspan="1"><p>Setup</p></th><th colspan="1" rowspan="1"><p>Memory tự học</p></th><th colspan="1" rowspan="1"><p>Token cost</p></th><th colspan="1" rowspan="1"><p>Best for</p></th></tr><tr><td colspan="1" rowspan="1"><p><strong>Hermes</strong></p></td><td colspan="1" rowspan="1"><p>1 lệnh</p></td><td colspan="1" rowspan="1"><p>Có - persistent SQLite</p></td><td colspan="1" rowspan="1"><p>Thấp (dual compression)</p></td><td colspan="1" rowspan="1"><p>Personal assistant</p></td></tr><tr><td colspan="1" rowspan="1"><p>CrewAI</p></td><td colspan="1" rowspan="1"><p>2-3 ngày</p></td><td colspan="1" rowspan="1"><p>Manual setup</p></td><td colspan="1" rowspan="1"><p>Vừa</p></td><td colspan="1" rowspan="1"><p>Multi-agent team</p></td></tr><tr><td colspan="1" rowspan="1"><p>LangGraph</p></td><td colspan="1" rowspan="1"><p>10-14 ngày</p></td><td colspan="1" rowspan="1"><p>Manual persistence</p></td><td colspan="1" rowspan="1"><p>Thấp nhất</p></td><td colspan="1" rowspan="1"><p>Production enterprise</p></td></tr><tr><td colspan="1" rowspan="1"><p>AutoGen</p></td><td colspan="1" rowspan="1"><p>5-7 ngày</p></td><td colspan="1" rowspan="1"><p>Manual</p></td><td colspan="1" rowspan="1"><p>Cao nhất</p></td><td colspan="1" rowspan="1"><p>Research, code execution</p></td></tr></tbody></table>

Hermes có 157k GitHub stars, 70+ built-in tools, kết nối 20+ messaging platform (Telegram, Discord, Slack, WhatsApp, Signal...), hỗ trợ 200+ models qua OpenRouter, deploy từ $5 VPS đến Vercel Sandbox. v0.14.0 ra ngày 16/5/2026 bổ sung SuperGrok OAuth - dùng subscription quota của Grok, không cần API key riêng.

## Cài đặt và kết nối Grok

**Bước 1 - Install Hermes** (Linux/macOS/WSL2):

```
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
source ~/.bashrc
hermes setup
```

Setup wizard hỏi model/provider muốn dùng. Windows native có beta installer riêng nhưng WSL2 vẫn ổn định hơn. Sau khi setup, chạy terminal UI:

```
hermes
# hoặc
hermes --tui
```

**Bước 2 - Kết nối Grok qua OAuth** (nếu đã có SuperGrok):

```
hermes auth add xai-oauth
```

Hermes mở browser đến accounts.x.ai, login với tài khoản Grok/SuperGrok, approve - token được lưu ở `~/.hermes/auth.json` và tự refresh. Cùng token này dùng cho chat, image gen, TTS, video gen và X search. Chạy Hermes với Grok:

```
hermes --provider xai-oauth
```

Lưu ý: một số tài khoản SuperGrok gặp HTTP 403 do xAI enforce allowlist nghiêm ngặt - nếu gặp thì cần fallback sang `XAI_API_KEY` trả phí.

## Research agent đầu tiên

Khi Hermes đang chạy với Grok, paste prompt này vào - và đây là agent đầu tiên của bạn:

```
You are my AI research agent.

Your job is to track AI agents, coding tools, model updates, startup ideas, and useful internet trends.

Use Grok/X context when live discussion matters.

For every research task, return:
1. Short summary
2. Key updates
3. Useful links
4. Builder opportunities
5. Content ideas
6. Hype/noise to ignore

Write in simple language. Keep it useful and easy to skim.

First task: Research the last 24 hours of AI agents and coding tools.
```

Đây không còn là chatbot. Đây là một hệ thống: Grok làm research brain với live X context, Hermes làm memory/workflow, prompt của bạn làm quy trình. Khi research agent chạy tốt, mở rộng thành content agent, coding agent, planning agent - bất kỳ workflow nào bạn lặp đi lặp lại hàng ngày.

## Kết

Kỷ nguyên agent không yêu cầu bạn build AGI. Yêu cầu duy nhất là 1 agent nhỏ giải quyết 1 workflow thật - rồi mở rộng từ đó. Hermes + Grok là điểm khởi đầu thực tế nhất hiện tại: install nhanh, memory tự học, SuperGrok OAuth không cần key riêng, 70+ tools sẵn, deploy rẻ.

Via [hermes-agent.nousresearch.com/docs](https://hermes-agent.nousresearch.com/docs/) và [GitHub](https://github.com/nousresearch/hermes-agent).