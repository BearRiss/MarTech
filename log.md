## [2026-08-12] ingest | Khởi tạo Bộ Não Thứ 2 (LLM Wiki) MarTech/AI/Agent — tạo cấu trúc raw + wiki + .hermes.md + index + log

## [2026-08-12] ingest | Nguồn mẫu vi-du-agentic-ai-2026 (bài demo): tạo sources/vi-du-agentic-ai-2026, concepts/agentic-ai, concepts/ai-agent — cập nhật index

## [2026-08-12] ingest | Di chuyển tài liệu từ HermesVault sang MarTech: security files -> raw/security/; daily notes -> raw/notes/; hợp nhất AGENTS+MEMORY vào .hermes.md

## [2026-08-12] ingest | Tạo kho skills/: index.md (91 skills chia theo mục đích) + README.md + quy tắc cập nhật vào .hermes.md §16

## [2026-08-12] ingest | Hoàn thiện skills/index.md: đủ 91 skill độc nhất, bỏ trùng agent-reach, thêm grill-me

## [2026-08-12] ingest | git init + commit đầu (da94e43); xoá backup HermesVault cũ theo lệnh BOSS

## [2026-08-12] ingest | Cài 19 skill HyperFrames (HeyGen, audit PASS, Duyệt B) + CLI npx hyperframes; tái cấu trúc skills/ thành files-nhóm (key); grill-me -> .hermes.md §17 + memory

## [2026-08-12] ingest | Gộp thư mục Clippings (root + raw) vào raw/articles/; xoá Clippings; thêm §18 Web Clipper -> raw/articles vào .hermes.md

## [2026-08-12] ingest | Graph Engineering với Claude (Donnie Chu): tạo sources/graph-engineering-claude-14-buoc + concepts/graph-engineering + agent-workflow-topology + reasoning-plumbing-verification; cập nhật index

## [2026-08-12] ingest | Phương án A (BOSS duyệt): cấu hình colorGroups màu theo tag trong graph.json + quy ước §19 + gán nested tag cho 7 note wiki

## [2026-08-12] ingest | Ingest 2 bài còn lại: Làm YouTube bằng AI (source+playbook 5 bước) + Learning Resources MarTech Hub (source); cập nhật index

## [2026-08-12] ingest | Ingest 8 bài multi-agent: 8 source + 2 concept (orchestration-patterns, agentic-ai-architecture) + 1 synthesis (multi-agent-systems-tong-hop); cập nhật index

## [2026-08-12] ingest | Tạo concept riêng deep-research (tách từ synthesis); quy ước §19: bài Deep-Research bắt buộc gắn tag ai/agent/deep-research (màu cam) + link [[deep-research]]; cập nhật graph.json

## [2026-08-12] schema | Nâng cấp Bộ Não 2 thành research vault: .hermes.md §20-§30 (chuỗi 5 cổng, evidence operator) — BOSS duyệt plan
## [2026-08-12] ingest | Seed lớp bằng chứng: 12 nguồn + 8 findings + 3 claims (CLM-0001/2/3, đều proposed) + queue + run-2026-08-12-01; verified/ rỗng
## [2026-08-12] ingest | Nối cầu: source research-agent-vault-evidence thêm links claim + index mục Evidence
## [2026-08-14] schema | Pipeline ingest LLM-extract → code-verify → staging: 6 module ingest/ + 63 test; .hermes.md §31 (bất biến canonical, ngưỡng 0.97/0.80, guard số liệu+phủ định, cấm quote nối '...')
## [2026-08-14] fix | Lỗi chí tử bản đầu: fuzzy so CẢ FILE với quote → ratio ~0.02 → mọi quote lệch 1 dấu cách bị gán 'bịa'. Đo thật SRC-0002: cũ 0.0384 vs mới 0.9975 cùng input. Đã đổi sang so trên cửa sổ; test_corpus.py canh vĩnh viễn
## [2026-08-14] ingest | Chuyển 12 file Clippings/ → raw/articles/ (SRC-0013..0024 sai path): nguồn resolve được 12/24 → 24/24. Còn 4 bản clip trùng chưa xoá
## [2026-08-14] schema | Nâng 13 finding cũ lên char-offset: 4 gắn offset, 5 heal tự động (mất **bold**), 3 heal thủ công (FND-0005/0006/0012), FND-0004 tách thành FND-0017+FND-0018 (superseded). Audit: 14/14 truy vết đúng ký tự (100%)
## [2026-08-14] tool | ingest/resolve.py — resolver click-to-source (USP): id → span ký tự + line:col + obsidian:// URI; --check-all làm cổng chất lượng, chỉ exit 0 khi phủ 100%
## [2026-08-14] ingest | Xoá 4 bản clip trùng + bỏ thư mục Clippings/ (thân bài khớp 100% với raw/articles, chỉ khác frontmatter created:; URL sạch của SRC-0004 đã có sẵn trong sources.jsonl) — DEC-0007
## [2026-08-14] fix | Truy ra gốc rễ clip lạc chỗ: storage Obsidian Web Clipper (Edge/Default) vẫn để "path":"Clippings" — mặc định gốc, chưa từng áp §18. Thêm cổng chặn find_stray_clips() vào run.py doctor (exit 1 ngay từ file clip lạc đầu tiên) + tests/test_doctor.py; §18 ghi rõ cách sửa tay trong extension
## [2026-08-14] fix | Đính chính §18: bằng chứng clipper trỏ sai là LỊCH SỬ clip ({"action":"addToObsidian","path":"Clippings"}), không phải file cấu hình template — đọc storage extension lúc Edge đang chạy ra dữ liệu cũ, không dùng để xác nhận cấu hình. Cách xác nhận đúng: clip thử 1 bài rồi chạy doctor. Thêm luật đặt Vault=MarTech thay vì Last used
