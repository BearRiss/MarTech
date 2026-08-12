# Index — Kho Kỹ Năng (Skills)

> Toàn bộ kỹ năng của hệ thống BOSS, chia theo **mục đích sử dụng**. Mỗi dòng: `<tên> — tác dụng tóm tắt (nhóm hệ thống)`.
> Cập nhật mỗi khi cài/tạo skill mới. Quy tắc chi tiết: [skills/README.md](README.md).

## 📺 YouTube & Video
- **youtube-full** — Chat/lấy transcript, tìm kiếm video, kênh, playlist, research nội dung video (media).
- **youtube-content** — Transcript YouTube → tóm tắt, thread, blog (media).
- **ascii-video** — Chuyển video/audio thành video ASCII màu MP4/GIF (creative).
- **manim-video** — Tạo video animation toán/thuật toán kiểu 3Blue1Brown (creative).

## 📘 Facebook
- *(dùng skill đa nền tảng)* → xem **agent-reach** ở nhóm "Web & Internet" bên dưới.

## 🐦 X (Twitter)
- *(dùng skill đa nền tảng)* → xem **agent-reach** ở nhóm "Web & Internet" bên dưới.

## 🎵 Music & Audio
- **songwriting-and-ai-music** — Kỹ thuật viết nhạc + prompts Suno AI music (creative).
- **songsee** — Phân tích âm thanh: spectrogram, mel, chroma, MFCC (media).
- **gif-search** — Tìm/tải GIF từ Tenor qua curl + jq (media).

## 🎨 Content & Sáng tạo nội dung
- **humanizer** — Biến văn bản AI thành giọng văn tự nhiên như người, bỏ "mùi AI" (creative).
- **baoyu-infographic** — Tạo infographic: 21 layout × 21 style (creative).
- **architecture-diagram** — Vẽ sơ đồ kiến trúc/cloud/infra SVG nền tối (creative).
- **excalidraw** — Vẽ sơ đồ vẽ tay Excalidraw JSON (architecture, flow, seq) (creative).
- **ascii-art** — Tạo ASCII art: pyfiglet, cowsay, boxes, ảnh→ASCII (creative).
- **design-md** — Viết/xác thực file token spec DESIGN.md của Google (creative).
- **popular-web-designs** — 54 hệ design hệ thống thật (Stripe, Linear, Vercel) làm HTML/CSS (creative).
- **sketch** — Mockup HTML dùng nhanh: 2–3 biến thể để so sánh (creative).
- **pretext** — Dựng browser demo với text layout không DOM (creative).
- **claude-design** — Thiết kế artifact HTML 1 lần (landing, deck, prototype) (creative).
- **p5js** — Sketch p5.js: gen art, shader, tương tác, 3D (creative).
- **touchdesigner-mcp** — Điều khiển TouchDesigner qua MCP twozero (creative).

## 🖼️ Images & Design
- **comfyui** — Sinh ảnh/video/audio qua diffusion workflow (creative).

## 💻 Coding & Phát triển phần mềm
- **claude-code** — Giao coding cho Claude Code CLI (feature, PR) (autonomous-ai-agents).
- **codex** — Giao coding cho OpenAI Codex CLI (feature, PR) (autonomous-ai-agents).
- **opencode** — Giao coding cho OpenCode CLI (feature, PR review) (autonomous-ai-agents).
- **computer-use** — Điều khiển desktop nền không chiếm focus (autonomous-ai-agents).
- **merge-reconciler** — Giải quyết merge conflict giữa agent một cách trung lập (autonomous-ai-agents).
- **hermes-agent** — Cấu hình, theme, mở rộng, điều phối Hermes Agent (autonomous-ai-agents).
- **test-driven-development** — TDD: RED-GREEN-REFACTOR, test trước code (software-development).
- **systematic-debugging** — Debug theo 4 pha tìm root cause (software-development).
- **requesting-code-review** — Review trước commit: scan bảo mật, quality gate, auto-fix (software-development).
- **simplify-code** — Dọn code gần đây bằng 4-agent song song (software-development).
- **spike** — Thí nghiệm nhanh để validate ý tưởng trước khi build (software-development).
- **plan** — Viết kế hoạch markdown vào .hermes/plans/; không thực thi (software-development).
- **dogfood** — QA khám phá web app: tìm bug, bằng chứng, báo cáo (software-development).
- **node-inspect-debugger** — Debug Node.js qua --inspect + CDP CLI (software-development).
- **inspecting-hermes-desktop-dom** — Đọc DOM/CSS Hermes desktop qua CDP (software-development).
- **hermes-agent-skill-authoring** — Viết SKILL.md in-repo: frontmatter + cấu trúc (software-development).

## 🤖 AI Agents & Orchestration
- **omh-autopilot** — Pipeline: interview→plan→execute→QA→verify (idea→code) (omh).
- **omh-deep-interview** — Phỏng vấn Socratic làm rõ yêu cầu mơ hồ (omh).
- **omh-deep-research** — Nghiên cứu web song song; subagent→synthesis→verify citation (omh).
- **omh-ralph** — Execute plan: 1 task/call, verify evidence (omh).
- **omh-ralph-driver** — Điều phối omh-ralph: dispatch, evidence, commit hygiene (omh).
- **omh-ralph-task** — Execute 1 task omh-ralph: file-scope, commit, report (omh).
- **omh-ralplan** — Planner+Architect+Critic→plan đồng thuận (≤3 vòng) (omh).
- **omh-ralplan-driver** — Điều phối omh-ralplan: context, rounds, distillation (omh).
- **omh-triage** — Triage backlog issue đa vai đồng thuận (omh).
- **omh-triage-driver** — Điều phối omh-triage: khi nào dùng, chạy rounds (omh).

## 📊 Data & ML / MLOps
- **huggingface-hub** — HF CLI: tìm/tải/upload model, dataset (mlops).
- **llama-cpp** — Inference GGUF local + tìm model trên HF Hub (mlops).
- **weights-and-biases** — Log ML experiments, sweep, model registry (mlops).

## 🔬 Nghiên cứu (Research)
- **arxiv** — Tìm paper arXiv theo keyword/author/category/ID (research).
- **llm-wiki** — LLM Wiki Karpathy: xây/query KB markdown liên kết (research).
- **blogwatcher** — Giám sát blog + RSS/Atom feeds qua blogwatcher-cli (research).
- **competitor-news-monitor** — Theo dõi tin tức quan trọng của công ty được chỉ định (research).
- **grounded-citations** — Neo câu trả lời/tài liệu vào nguồn trích dẫn kiểm chứng (research).

## ✉️ Email
- **email-inbox-triage** — Xử lý inbox: ưu tiên thread, soạn reply an toàn (email).
- **himalaya** — Email qua CLI: IMAP/SMTP từ terminal (email).

## 📁 GitHub & Programming workflow
- **codebase-inspection** — Đếm LOC, ngôn ngữ, tỷ lệ codebase bằng pygount (github).
- **github-auth** — Setup GitHub auth: token, SSH keys, gh CLI login (github).
- **github-code-review** — Review PR: diff, inline comment qua gh/REST (github).
- **github-issue-to-pr** — Đưa issue thành PR verified với CI state trung thực (github).
- **github-issues** — Tạo, triage, label, assign issue qua gh/REST (github).
- **github-pr-workflow** — Vòng đời PR: branch, commit, open, CI, merge (github).
- **github-repo-management** — Clone/tạo/fork repo; quản lý remote, release (github).

## 📄 Productivity & Documents
- **airtable** — Airtable REST API: CRUD record, filter, upsert (productivity).
- **document-to-action-items** — Trích nghĩa vụ, deadline, task có citation từ tài liệu (productivity).
- **docx** — Tạo/đọc/sửa/template Word .docx (productivity).
- **google-workspace** — Gmail, Calendar, Drive, Docs, Sheets qua gws CLI/Python (productivity).
- **maps** — Geocode, POI, route, timezone qua OpenStreetMap/OSRM (productivity).
- **meeting-action-items** — Biến meeting notes thành decision, owner, ticket có citation (productivity).
- **nano-pdf** — Sửa text trong PDF sẵn có qua prompt tự nhiên (productivity).
- **notion** — Notion API + ntn CLI: page, database, markdown, Workers (productivity).
- **ocr-and-documents** — Trích text từ PDF/scan (pymupdf, marker-pdf) (productivity).
- **pdf** — Tạo/đọc/ghép/điền/khoá PDF (productivity).
- **powerpoint** — Tạo/đọc/sửa .pptx bằng python-pptx (productivity).
- **product-price-monitor** — Theo dõi giá sản phẩm/chuyến bay; cảnh báo khi đạt mục tiêu (productivity).
- **teams-meeting-pipeline** — Tóm tắt họp Teams, job replay, Graph subscriptions (productivity).
- **weekly-review-planning** — Reset tuần: commitments, việc treo, kế hoạch tuần sau (productivity).
- **xlsx** — Tạo/đọc/sửa Excel .xlsx workbook + CSV (productivity).

## 📝 Ghi chú & Second Brain
- **obsidian** — Đọc, tìm, tạo, sửa note trong Obsidian vault (note-taking).
- **obsidian-second-brain** — Dựng Obsidian Second Brain khi BOSS yêu cầu (note-taking).

## 🕹️ Games & Smart Home
- **clawether** — Kết nối agent tới ClawAether, chơi game qua API công cộng (—).
- **openhue** — Điều khiển đèn Philips Hue, scene, room qua OpenHue CLI (smart-home).

## 🔒 An ninh & Bảo mật
- **skill-intake-vetting** — Vet & cài skill ngoài theo Zero-Trust (security).
- **zero-trust-object-audit** — Vet đối tượng trước cài theo chính sách Zero-Trust của BOSS (security).
- **abusing-dpapi-for-credential-access** — Giải mã DPAPI secrets Windows (red-team authorized) (—).
- **resemble-detect** — Phát hiện deepfake audio/image/video + an toàn media (—).

## 🔍 Web & Internet
- **agent-reach** — Truy cập/tìm kiếm mọi nền tảng web & MXH này — skill đa nền tảng chính (communication).
- **defuddle** — Trích nội dung bài viết sạch từ trang web/HTML local, bỏ rác (—).

## 🛠️ Nội bộ / Hệ thống
- **grill-me** — Phỏng vấn gay gắt để mài sắc một kế hoạch hoặc thiết kế (—).
- **windows-execution-fix** — Sửa lỗi chạy script Python Windows trong Hermes skills (—).
- **test-format** — Skill thử nghiệm để kiểm tra format (—).