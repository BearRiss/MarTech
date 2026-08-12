---
type: source
tags: [martech, ai, ai/agent, agent, claude-md, context, memory]
created: 2026-08-12
updated: 2026-08-12
sources: [raw/articles/CLAUDE.md File 65 dòng lên 1 GitHub Trending với 106.000 stars - và 21 quy tắc bạn nên biết.md]
verified:
---

# Source: CLAUDE.md — 65 dòng lên GitHub Trend 106K stars

> **Nguồn gốc:** Donnie Chu, đăng 2026-05-02 tại [donniechu.com/posts/claude-md-21-quy-tac-github-trending](https://www.donniechu.com/posts/claude-md-21-quy-tac-github-trending). Repo [forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills)
> **Ngày ingest:** 2026-08-12

## Tóm tắt
File markdown 65 dòng (không code) của Forrest Chang đạt 106K stars. 4 nguyên tắc dạy AI cách làm việc với bạn thay vì bắt đầu từ zero mỗi session. Báo cáo tăng code accuracy 65%→94% (methodology chưa công bố đầy đủ — xem là tín hiệu hướng dẫn, không phải benchmark cứng).

## 4 nguyên tắc cốt lõi
| Nguyên tắc | Rule | Giải quyết |
|---|---|---|
| Think Before Coding | Don't assume. Ask. | AI tự đoán intent |
| Simplicity First | Minimum code, nothing speculative | Over-engineer |
| Surgical Changes | Touch only what you must | Rewrite cả file khi fix 1 bug |
| Goal-Driven Execution | Give success criteria, not commands | Output mơ hồ |

## Key takeaways
1. CLAUDE.md = **behavioral context** (probabilistic, không deterministic) — thẻ nhớ vĩnh viễn của dự án; hoạt động cho writer/marketer/researcher/business owner, không chỉ dev.
2. 21 quy tắc (mở rộng) chia 4 nhóm: communication, behavior, context, memory & continuity (duy trì MEMORY.md, ghi fail logs).
3. **Giới hạn:** >200 dòng → model ignore rules đồng đều. Less is more. Không dùng để enforce code formatting (việc của linter).
4. 106K stars = bằng chứng "sự thất vọng lan rộng" (the confident junior dev) — mọi người cần guardrails.
5. Karpathy KHÔNG viết file này — Forrest Chang viết, lấy cảm hứng từ tweet Karpathy.

## Liên quan
- [[lam-youtube-bang-ai-quy-trinh]] (dùng CLAUDE.md-style) · [[multi-agent-systems-tong-hop]]