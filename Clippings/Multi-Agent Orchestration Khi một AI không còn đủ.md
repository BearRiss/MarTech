---
title: "Multi-Agent Orchestration: Khi một AI không còn đủ"
source: "https://www.donniechu.com/posts/multi-agent-orchestration?back=%2Ftopics%2Farchitecture"
author:
  - "[[Donnie Chu]]"
published: 2026-05-02
created: 2026-08-12
description: "Anthropic's multi-agent research system vượt single Opus 4 tới 90.2% hiệu suất trên internal evaluation - token usage giải thích 80% variance. Kiến trúc hub-and-spoke chia task cho specialist agents chuyên biệt, mỗi agent chỉ làm một việc cực tốt. Quy tắc bị vi phạm nhiều nhất: context KHÔNG tự động truyền giữa agents - phải pass tường minh hoàn toàn. Ba failure mode phổ biến nhất là narrow decomposition, lost context, và telephone effect."
tags:
  - "clippings"
---
## TL;DR

Một AI agent giỏi nhiều thứ nhưng không thể giỏi tất cả cùng lúc - giống như một nhân viên kiêm nghiên cứu, viết lách, phân tích, và lập trình sẽ làm hỏng tất cả.

**Multi-agent orchestration** giải quyết điều này bằng cách xây dựng một **đội nhóm**: mỗi agent chuyên một việc, một coordinator điều phối tổng thể.

Anthropic's multi-agent research system - Opus 4 lead + Sonnet 4 specialist subagents chạy song song - **vượt single agent Opus 4 tới 90.2%** trên internal evaluation.

McKinsey ghi nhận 23% tổ chức đã scale agentic AI, 62% đang thử nghiệm. Đây không còn là công nghệ tương lai.

## Giới hạn cứng của single agent

Bất kỳ developer nào làm việc lâu với AI đều gặp ba bức tường này:

- **Context overload:** Codebase lớn, task phức tạp tràn ngập context window. Agent bắt đầu quên chi tiết, hallucinate, làm việc kém dần.
- **No specialization:** Một agent làm data layer + API + UI + tests cùng lúc là *jack of all trades, master of none*. Agent chỉ biết về database sẽ viết database code tốt hơn agent biết hết cả stack.
- **No coordination:** Ngay cả khi spawn thêm agents, chúng không thể giao tiếp, chia sẻ task list, hay giải quyết dependency. Càng nhiều agent không có coordination = càng hỗn loạn.

Ba focused agents chạy song song **luôn vượt** một generalist agent làm việc gấp ba lần - nhờ parallelism (3x throughput), specialization (focused context), và isolation (không conflict).

## Kiến trúc nền tảng: hub-and-spoke

Mọi hệ thống multi-agent hiệu quả đều tuân theo một pattern cơ bản: **hub-and-spoke**.

**Hub** (coordinator agent) là trung tâm. Nó nhận goal từ user, phân rã thành subtask, quyết định specialist nào xử lý gì, truyền context giữa các specialist, và lắp ráp output cuối cùng.

**Spokes** (specialist agents) là chuyên gia tập trung. Mỗi agent có một vai trò rõ ràng, bộ công cụ nhỏ tối ưu cho vai trò đó, và system prompt giới hạn nó trong chuyên môn của mình.

Toàn bộ communication chạy qua coordinator. Specialists không bao giờ nói chuyện trực tiếp với nhau. Coordinator là điểm duy nhất cho routing, quality control, và assembly - đồng thời là điểm quan sát duy nhất khi cần debug.

![IMG_6738.png](https://blue-sky-ideas.mated.dev/uploads/1777782898802-9897128267198681.webp)

Ngoài hub-and-spoke, các pattern khác bao gồm sequential pipeline (output của agent này là input của agent tiếp theo), concurrent/parallel (nhiều agents xử lý cùng một vấn đề từ các góc độ khác nhau), và group chat (agents tranh luận để đạt consensus). Trong thực tế, một hệ thống production thường kết hợp nhiều pattern.

## Quy tắc bị vi phạm nhiều nhất

Đây là lỗi số một trong mọi hệ thống multi-agent, và nó không phải lỗi hiển nhiên:

> **Specialist agents KHÔNG tự động kế thừa conversation history của coordinator.**

Khi coordinator spawn một specialist, specialist đó bắt đầu với **context trắng hoàn toàn**. Nó không biết gì. Nó không đọc conversation history. Nó không thấy output của specialists khác. Nó có zero awareness về bất cứ điều gì ngoài những gì bạn explicitly include trong prompt của nó.

Hầu hết mọi người giả định rằng coordinator biết hết thì specialist cũng biết hết. Sai hoàn toàn.

Nếu coordinator đã thu thập research data và muốn writing specialist viết report, coordinator **phải include toàn bộ research data** trong prompt của writing specialist. Chỉ nói "viết report dựa trên research của chúng ta" - writing specialist không có khái niệm research đó là gì.

Phiên bản đúng dài hơn. Và đó là phiên bản duy nhất hoạt động. Mọi context mà specialist cần phải được explicitly include - không có ngoại lệ.

## Ai đang dùng - và đang làm gì

Multi-agent orchestration đã vào production ở nhiều lĩnh vực:

- **BASF Coatings "Marketmind":** Supervisor architecture tích hợp Salesforce data + S&P 500 news, 1.000+ sales reps toàn cầu truy cập qua Microsoft Teams. Đang mở rộng sang Supply Chain, Procurement, People & Culture.
- **Tài chính:** 4 concurrent agents (fundamental, technical, sentiment, ESG) phân tích cùng một cổ phiếu đồng thời, tổng hợp thành khuyến nghị đầu tư toàn diện trong thời gian thực.
- **SRE/Incident Response:** Khi service outage xảy ra, manager agent tạo task ledger động, điều phối diagnostics + infrastructure + rollback + communication agents - tự động phục hồi không cần human intervention với low-risk incidents.
- **Software Engineering:** ChatDev, MetaGPT mô phỏng cả software company với CEO, CTO, Programmer, Reviewer agents. Claude Code Agent Teams: parallel frontend/backend/test agents trong isolated git worktrees.

## Ba failure mode phổ biến nhất

Research phân tích 150+ conversation traces xác định **14 failure modes** trong 3 nhóm. Ba lỗi đáng sợ nhất:

**1\. Narrow decomposition:** Coordinator phân rã "tác động AI lên các ngành" nhưng chỉ cover software và healthcare, bỏ qua finance, education, manufacturing, media, legal. Fix: yêu cầu coordinator liệt kê full scope trước khi phân rã, sau đó self-check: "Có major area nào bị thiếu không?"

**2\. Lost context:** Information do research agent tìm được không bao giờ reach được writing agent vì coordinator quên pass nó. Fix: coordinator phải include *tất cả* prior agent outputs trong prompt của agent tiếp theo. Build explicit context-passing vào workflow của coordinator.

**3\. Telephone effect:** Mỗi agent subtly thay đổi hoặc mất nuance từ output của agent trước. Sau 4 agents, chi tiết quan trọng bị pha loãng. Fix: include original source data ở mọi stage - không chỉ output của agent trước. Writer phải nhận raw research AND analysis, không chỉ analysis.

## Framework & phía trước

Ba framework đang dẫn đầu:

- **LangGraph** (47M monthly downloads, Klarna, Replit, Elastic, Uber, LinkedIn): graph-based workflow, tốt nhất cho production-grade pipelines với conditional branching và state checkpointing.
- **CrewAI**: role-based như tổ chức con người, 5.76x faster than LangGraph trong một số benchmark, tốt cho structured business workflows.
- **AutoGen/AG2** (Microsoft): conversational, agents hợp tác qua natural language dialogue, tốt cho iterative reasoning và human-in-the-loop scenarios.

Hai protocol đang chuẩn hóa interoperability: **MCP** (Model Context Protocol) cho tool discovery, và **A2A** (Agent2Agent Protocol, Google, 50+ tech partners) cho agent-to-agent messaging.

Roadmap rõ ràng: **context engineering** trở thành first-class discipline (context như compiled view, không phải mutable string), verification infrastructure bắt kịp generation speed, và "supervisor of supervisors" cho enterprise multi-layered orchestration.

Single agents vẫn hữu ích. Multi-agent teams mới là powerful. **Tương lai của AI không phải một agent làm tất cả - mà là đội nhóm agents** làm tất cả thật tốt.

Via: [Microsoft Azure](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns), [Databricks](https://www.databricks.com/blog/multi-agent-supervisor-architecture-orchestrating-enterprise-ai-scale), [arXiv - Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/html/2503.13657v1)