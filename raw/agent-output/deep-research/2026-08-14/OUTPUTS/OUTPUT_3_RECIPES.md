# OUTPUT 3: 15 C��NG TH��C TH��C CHI��N (RECIPES)
## T11-T15: Mỗi công thức = Bối cảnh + Bước 1-2-3 + Công cụ + Cách biết đủ + Cạm bẫy

**Ngày biên soạn:** 2026-08-14

---

## RECIPE 1: EVIDENCE-GRADE WEB ARCHIVE (Single URL)
**Bối cảnh:** Cần lưu bằng chứng pháp lý một trang web (hợp đồng, điều khoản, bài báo, bài đăng) - phải chứng minh được nội dung tại thời điểm X
**Mục tiêu:** WARC + hash + timestamp + redundant snapshot

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Capture full page (JS, CSS, images) | ArchiveBox (Docker) `archivebox add <URL>` | WARC + HTML + PNG + JSON metadata |
| 2 | Redundant snapshot tại third-party | Archive.today (manual) hoặc `curl -s "https://archive.today/submit/?url=<URL>"` | Archive.is link + timestamp |
| 3 | Verify integrity | SHA256 hash so sánh local vs Archive.today | Hash match confirmation |
| 4 | Index cho tìm kiếm sau | Meilisearch `archivebox index` | Full-text searchable |

**Cách biết đã đủ:** Có WARC file, hash SHA256 recorded, Archive.is link alive, indexed in Meilisearch
**Cạm bẫy:** 
- ArchiveBox cần Chrome/Playwright - deploy Docker đúng cách
- Archive.today block bot - dùng browser automation hoặc manual
- Dynamic content (React/Vue) - ArchiveBox render full, SingleFile chỉ static
- **Compliance:** Chỉ archive public content hoặc có quyền truy cập

---

## RECIPE 2: BATCH ARCHIVE + CHANGE MONITORING (1000+ URLs)
**Bối cảnh:** Compliance cần archive hàng ngày 1000+ URL (giá cả, điều khoản, quy hoạch, báo chí) + cảnh báo khi thay đổi
**Mục tiêu:** Automated pipeline với change detection

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Chuẩn bị URL list | CSV/JSON với metadata (category, priority, frequency) | `urls.csv` |
| 2 | Batch archive | ArchiveBox `archivebox add --depth=1 < urls.txt` | WARC batch + SQLite index |
| 3 | Setup change detection | changedetection.io thêm từng URL hoặc import OPML | Monitor config |
| 4 | Webhook alert | changedetection.io → n8n/Telegram/Email | Real-time change notification |
| 5 | Daily diff report | ArchiveBox diff + changedetection summary | Markdown report |

**Cách biết đã đủ:** Tất cả URLs đã archive, change detection active, alert test pass
**Cạm bẫy:**
- Rate limit: ArchiveBox sequential, dùng `--workers` cẩn thận
- changedetection.io cần cấu hình selector cho từng site (CSS selector)
- Storage: WARC lớn, cần cleanup policy (gi�� 90 ngày)
- **Compliance:** Không monitor trang đăng nhập/private

---

## RECIPE 3: VN COMPANY 360° DUE DILIGENCE (MST → Full Profile)
**Bối cảnh:** Due diligence công ty VN trước khi ký hợp đồng/đầu tư/tuyển dụng cấp cao
**Mục tiêu:** Unified profile: đăng ký + pháp lý + tài chính + IP + đất + reputation + network

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Resolve MST từ tên | GDT MST Lookup (tracuunnt.gdt.gov.vn) fuzzy search | MST chính xác + tên chuẩn |
| 2 | Parallel fetch 8 nguồn | **Song song:** GDT + Tòa án + NOIP + LandInfo + Cafef + News (Voz/Tinhte/VnExpress) + Xử phạt PDF | 8 JSON responses |
| 3 | Entity resolution | Merge by MST + tên + địa chỉ → unified entity | Single entity profile |
| 4 | Risk scoring | Rules: vụ án (30đ) + xử phạt (20đ) + nợ xấu (25đ) + negative news (15đ) + network risk (10đ) | Score 0-100 + breakdown |
| 5 | Evidence capture | ArchiveBox capture key pages (GDT, Tòa án, NOIP, news) | WARC evidence bundle |
| 6 | Network graph | Recursive 1 level: cổ đông, giám đốc, công ty con, địa chỉ chung | Graph JSON + visualization |

**Cách biết đã đủ:** 8 nguồn core hoàn tất, risk score emitted, evidence bundle ready, graph 1-level done
**Cạm bẫy:**
- **VN Gov sites cần browser automation** (Playwright) - GDT, VBPL, NOIP, LandInfo block HEADless
- Xử phạt: dữ liệu phân tán PDF các bộ/ngành, cần NER extract
- Voz/Tinhte: cần cookie/login để xem full content
- **Compliance:** [NĐ-13/2023-VN] - chỉ dùng cho DD có sự đồng ý, không marketing

---

## RECIPE 4: SEMANTIC CODE SEARCH ACROSS PRIVATE REPOS
**Bối cảnh:** Team 50 repos, cần tìm "retry logic với exponential backoff cho HTTP call" dù tên hàm khác nhau
**Mục tiêu:** Top 10 kết quả semantic + structural, feed vào LLM refactor

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Index codebase | SeaGOAT `seagoat index /path/to/repos --recursive` | Vector index (local) |
| 2 | Structural filter | AST-grep `sg run -p 'try: $A except: $B' --lang python /path/to/repos` | Pattern matches |
| 3 | Semantic query | SeaGOAT `seagoat search "retry with exponential backoff for HTTP requests"` | Top-k semantic results |
| 4 | Hybrid rank | Kết hợp: BM25(keyword) + Vector(semantic) + AST(structural) weight 0.3/0.5/0.2 | Ranked results |
| 5 | Context expand | Mỗi kết quả: ±20 dòng, import chain, test file | Rich context |
| 6 | Export LLM-ready | Markdown với file:line, token count | LLM context package |

**Cách biết đã đủ:** Top 10 kết quả confidence > 0.7, token budget < 8k cho LLM
**Cạm bẫy:**
- SeaGOAT index lần đầu chậm (embedding all files) - chạy nightly
- AST-grep pattern viết YAML - learning curve
- Private code: **KH��NG** dùng cloud API (Sourcegraph cloud, GitHub Copilot)
- **Compliance:** [CH�� D��NG PH��NG TH��] - chỉ search code có quyền truy cập

---

## RECIPE 5: API BREAKING CHANGE DETECTION (OpenAPI/GraphQL)
**Bối cảnh:** Theo dõi API partner/public có breaking change không, alert trước khi deploy
**Mục tiêu:** Automated diff + classification + migration guide

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Fetch current spec | `curl -H "Authorization: Bearer $TOKEN" https://api.example.com/openapi.json` | `current.json` |
| 2 | Compare với baseline | openapi-diff `openapi-diff baseline.json current.json --output markdown` | Diff report |
| 3 | Classify changes | Script parse diff: BREAKING (remove field, change type, required added) vs NON_BREAKING | Classification |
| 4 | Impact analysis | Nếu có consumer registry → check affected consumers | Impact list |
| 5 | Alert + Guide | n8n webhook → Slack/Email với diff + migration guide cho breaking changes | Alert sent |

**Cách biết đã đủ:** Diff completed, breaking changes flagged, alert delivered
**Cạm bẫy:**
- GraphQL: dùng `graphql-schema-diff`
- gRPC: dùng `buf breaking`
- Baseline cần version control (Git/S3)
- **Compliance:** Chỉ check API public hoặc có authorization

---

## RECIPE 6: VN VIDEO TRANSCRIPT PIPELINE AT SCALE (1000 videos)
**Bối cảnh:** Market research cần transcript + search 1000 video YouTube/TikTok VN về "bất động sản"
**Mục tiêu:** Transcript + speaker diarization + topic segments + semantic search

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Discover URLs | yt-dlp `yt-dlp --flat-playlist "https://www.youtube.com/@channel" -j \| jq -r .url` | `urls.txt` (1000 lines) |
| 2 | Batch download audio | yt-dlp `yt-dlp -x --audio-format wav --audio-quality 0 -o "%(id)s.%(ext)s" -a urls.txt` | 1000 .wav files |
| 3 | ASR batch (CPU) | faster-whisper `for f in *.wav; do faster-whisper "$f" --model medium --language vi --output_format json; done` | 1000 JSON transcripts |
| 4 | Speaker diarization | WhisperX (nếu meeting/interview) `whisperx audio.wav --diarize` | Transcript + speakers |
| 5 | Topic segmentation | LLM (Ollama qwen2.5:7b) prompt: "Chia transcript thành các chủ đề, tóm tắt từng chủ đề" | Segments + summaries |
| 6 | Vector index | Qdrant `upsert` segments với embedding (sentence-transformers) | Semantic search ready |
| 7 | Search UI | Meilisearch/Qdrant query: "tìm đoạn nói về quy hoạch 1/500" | Relevant segments |

**Cách biết đã đủ:** 1000 video processed, error rate < 20%, search returning relevant results
**Cạm bẫy:**
- **yt-dlp: [ToS-RISK]** - rate limit, respect robots.txt, không commercial redistribution
- TikTok/Reels: khó download hơn YouTube, cần cookie
- GPU memory: faster-whisper batch size tùy VRAM
- VN ASR: faster-whisper medium tốt, Moonshine emerging better
- **Compliance:** Chỉ video công khai, không private/cá nhân

---

## RECIPE 7: VIDEO EVIDENCE VERIFICATION (Chronolocation + Deepfake)
**Bối cảnh:** Kiểm chứng video bằng chứng: "Video này quay ngày X tại địa điểm Y, có edit không?"
**Mục tiêu:** Verdict CONSISTENT / INCONSISTENT / INCONCLUSIVE + evidence package

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Metadata extract | ExifTool `exiftool -time:all -gps:all video.mp4` + ffprobe `ffprobe -show_streams video.mp4` | Creation time, GPS, camera, software |
| 2 | Keyframe extract | ffmpeg `ffmpeg -i video.mp4 -vf "select='eq(pict_type,I)'" -vsync 0 keyframe_%04d.jpg` | Keyframes (I-frames) |
| 3 | Reverse image search | Keyframes → Yandex Images / Google Lens / TinEye / Bing Visual (manual hoặc API) | Location matches |
| 4 | Chronolocation | SunCalc: nhập lat/lon + timestamp claimed → sun position, shadow direction → so sánh video | Sun match/mismatch |
| 5 | Forensics (ELA) | FotoForensics upload keyframe → Error Level Analysis → detect splicing/compression | Tampering indicators |
| 6 | Deepfake detect | Model (optional): DeepFakeDetector / custom → probability score | Deepfake probability |
| 7 | Corroboration | Weather API (thời tiết claimed time/place) + Sentinel satellite (same day) + News same time/place | Cross-reference |
| 8 | Evidence package | WARC capture + hash + all findings JSON + verdict | Legal-admissible bundle |

**Cách biết đã đủ:** Tất cả 7 checks hoàn tất, verdict emitted, evidence package ready
**Cạm bẫy:**
- Metadata có thể strip - kiểm tra cả container (mp4) và stream
- SunCalc cần lat/lon chính xác - reverse image search quan trọng
- ELA: false positive cao, cần chuyên gia xác nhận
- Deepfake detect: research only, không dùng làm bằng chứng duy nhất
- **Compliance:** [CH�� D��NG PH��NG TH��] - chỉ verify video public hoặc có quyền

---

## RECIPE 8: DATASET LICENSE + PII COMPLIANCE CHECK
**Bối cảnh:** Trước khi train model commercial, cần verify dataset license + PII + bias
**Mục tiêu:** Verdict ALLOW / ALLOW_WITH_CONDITIONS / DENY + mitigation

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Fetch metadata | huggingface_hub `hf_hub_download(dataset_id, "README.md")` + `dataset_card.json` | License, description, tags |
| 2 | License detect | SPDX tools parse license field → classify: permissive (MIT, Apache) / copyleft (GPL) / restrictive (CC-NC) / unknown | License class |
| 3 | PII scan | Presidio analyzer trên sample 10k records: email, phone, ID, address, name, VN CCCD | PII findings + count |
| 4 | Bias check (optional) | Label distribution, demographic representation (nếu có metadata) | Bias report |
| 5 | Dependency trace | Nếu derived dataset → trace upstream licenses | License chain |
| 6 | Verdict | Rules: UNKNOWN → DENY; RESTRICTIVE + commercial → DENY; PII > threshold → ALLOW_WITH_CONDITIONS (anonymize) | Verdict + reasoning |
| 7 | Mitigation | Nếu ALLOW_WITH_CONDITIONS: Presidio anonymize + re-save | Clean dataset |

**Cách biết đã đủ:** Verdict emitted, mitigation steps documented
**Cạm bẫy:**
- License unknown �� public domain - treat as restrictive
- PII detection false negative - sample size quan trọng
- VN PII: CCCD, BHXH, MST cá nhân - thêm regex custom
- **Compliance:** [GDPR] [NĐ-13/2023-VN] alignment

---

## RECIPE 9: LOCAL BREACH CHECK (HIBP k-anonymity, No Network Query)
**Bối cảnh:** Check email/phone VN có trong breach không, KH��NG gửi query ra HIBP API (privacy/air-gapped)
**Mục tiêu:** Local breach check với k-anonymity

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Download HIBP dump | `wget https://downloads.pwnedpasswords.com/passwords/pwned-passwords-sha1-ordered-by-count-v8.7z` (hoặc email dump) | Local dump file |
| 2 | Build k-anonymity index | Script: đ��c dump → tạo prefix map (first 5 hex chars) → SQLite/Redis | Prefix index |
| 3 | Check input | Hash input (SHA1 email/phone) → lấy 5 char prefix → query local index → compare full hash | Found/Not found |
| 4 | Batch check | CSV input → parallel check → report | Breach report per input |

**Cách biết đã đủ:** Tất cả input checked, report generated, zero network calls
**Cạm bẫy:**
- Dump size lớn (~30GB unzipped) - cần SSD
- Chỉ check password hash (SHA1), email dump riêng
- Update dump định kỳ (hàng tháng)
- **Compliance:** [CH�� D��NG PH��NG TH��] - hoàn toàn local, privacy-first

---

## RECIPE 10: THREAT INTEL DAILY DIGEST (VN Focus)
**Bối cảnh:** SOC cần daily digest: IOCs mới, VN data leak, APT campaign, vuln exploit in wild VN
**Mục tiêu:** Automated daily Markdown report + STIX import MISP

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Infrastructure recon | Subfinder + Amass + crt.sh cho watchlist domains → new subdomains, certs | New assets |
| 2 | Dark web/Telegram | Telethon userbot search VN keywords ("data leak", "VN", "MST", "CMND") trên channels | Leak mentions |
| 3 | Threat feeds | OTX + Abuse.ch (URLhaus, MalwareBazaar, ThreatFox) + CISA KEV + EPSS → filter VN-relevant | IOCs |
| 4 | Vuln prioritization | NVD + CISA KEV + EPSS + local honeypot → match watchlist tech stack | Actionable vulns |
| 5 | APT tracking | MISP/OpenCTI query APT32/OceanLotus/APT41 → new IOCs, TTPs | APT updates |
| 6 | Synthesize digest | Template Markdown: Executive summary + New assets + Leaks + IOCs + Vulns + APTs | Daily report |
| 7 | Deliver | n8n → Telegram/Email/Slack + STIX export → MISP/OpenCTI import | Delivered + imported |

**Cách biết đã đủ:** Report delivered 6AM daily, STIX imported, zero false positive critical alerts
**Cạm bẫy:**
- Telegram userbot: cần session management, rate limit
- False positive cao từ OTX/Abuse.ch - cần filter VN-specific
- **Compliance:** [CH�� D��NG PH��NG TH��] - chỉ monitor own assets / authorized / public intel

---

## RECIPE 11: REGULATORY CHANGE TRACKING VN (Luật mới/Ngành X)
**Bối cảnh:** Compliance cần biết ngay khi có luật mới/sửa đổi thuộc ngành "bất động sản" / "fintech" / "data"
**Mục tiêu:** Automated alert khi có văn bản mới liên quan

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | RSS feeds | VBPL RSS + Công báo điện tử RSS + Bộ Xây dựng/Bộ Tài chính/Bộ Công Thông RSS | Feed URLs |
| 2 | Fetch + Parse | Daily cron: fetch RSS → parse title, date, category, link | New documents |
| 3 | NLP classify | LLM (Ollama) prompt: "Phân loại văn bản này thuộc ngành gì: BĐS/Fintech/Data/Other? Trích xuất keywords" | Classified docs |
| 4 | Keyword filter | Regex match sector keywords (bất động sản, đất đai, fintech, dữ liệu cá nhân, an ninh mạng) | Relevant docs |
| 5 | Diff version | Nếu sửa đổi: so sánh với version cũ (VBPL version history) → highlight changes | Change diff |
| 6 | Alert | n8n webhook → Telegram/Email: "Luật BĐS mới: Nghị định XX/2026/NĐ-CP - thay đổi điều 5, 12, 23" | Alert sent |

**Cách biết đã đủ:** Daily check complete, relevant docs alerted, diff available
**Cạm bẫy:**
- VBPL/Công báo RSS có thể không đầy đủ - cần scrape backup
- Phân loại NLP cần few-shot examples VN legal terms
- **Compliance:** Public government data

---

## RECIPE 12: COMPETITOR MONITORING (Website + Social + Hiring + Tech)
**Bối cảnh:** Theo dõi đối thủ: giá sản phẩm, tuyển dụng, tech stack, funding, marketing
**Mục tiêu:** Weekly competitor intelligence report

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Website change | changedetection.io monitor competitor pricing/pages/product pages | Change alerts |
| 2 | Social media | YouTube/TikTok channel monitor (yt-dlp + RSS) + FB page (RSS bridge) | New content |
| 3 | Hiring signals | LinkedIn Jobs + TopCV/ITviec/TopDev RSS cho competitor company | New roles = strategy hint |
| 4 | Tech stack | StackShare + BuiltWith + Wappalyzer (monthly) | Stack changes |
| 5 | Funding/News | Crunchbase/Dealroom + VnExpress/Cafef/DealStreetAsia RSS | Funding news |
| 6 | Synthesize | Weekly n8n workflow → Markdown report: Changes + Hiring + Stack + Funding | Weekly report |

**Cách biết đã đủ:** Weekly report delivered, actionable insights highlighted
**Cạm bẫy:**
- LinkedIn: [ToS-RISK] [GDPR] - chỉ public data, không scrape mass
- FB: cần RSS bridge (rss-bridge) vì no official RSS
- **Compliance:** Public sources only

---

## RECIPE 13: FACT-CHECK PIPELINE (Bài báo/Đăng bài/��nh/Video)
**Bối cảnh:** Kiểm chứng tin tức: "Bài viết này thật không? ��nh/video có edit không? Nguồn gốc đâu?"
**Mục tiêu:** Verdict TRUE / FALSE / MISLEADING / UNVERIFIED + evidence

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Source trace | Tìm nguồn gốc: Google search by text/image → earliest publication | Original source |
| 2 | Deleted content | Nếu link chết: Wayback Machine + Archive.today → recover content | Archived version |
| 3 | Image verify | InVID-WeVerify: reverse search (Yandex/Google/TinEye) + ELA + metadata | Image verdict |
| 4 | Video verify | Recipe 7: Metadata + Chronolocation + ELA + Deepfake | Video verdict |
| 5 | Cross-reference | Tìm báo chí uy tín (VnExpress, VOV, Tuổi Trẻ, BBC, Reuters) confirm/deny | Corroboration |
| 6 | Entity verify | Claim về người/công ty → Recipe 3 (VN Entity 360) | Entity check |
| 7 | Verdict | Weighted: Source credibility (40%) + Cross-ref (30%) + Media forensics (20%) + Logic (10%) | Final verdict + confidence |

**Cách biết đã đủ:** Verdict emitted với confidence > 80%, evidence package ready
**Cạm bẫy:**
- Deleted content recovery: [ToS-RISK] paywall bypass
- Media forensics: false positive/negative - cần chuyên gia
- **Compliance:** Public interest journalism exception

---

## RECIPE 14: ACADEMIC LITERATURE MAP (Paper → Code → Dataset → Citation)
**Bối cảnh:** Research mới: cần hiểu landscape "VN NER" - paper quan trọng, code, dataset, benchmark, ai đang làm
**Mục tiêu:** Interactive literature map + reproducibility package

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Seed papers | Google Scholar / Semantic Scholar: "Vietnamese named entity recognition" → top 20 cited | Seed paper list |
| 2 | PaperWithCode | PapersWithCode task "Named Entity Recognition" + language "Vietnamese" → papers + code + dataset | Linked triad |
| 3 | Citation graph | Semantic Scholar API: citations + references → build graph | Citation network |
| 4 | Code reproducibility | GitHub repos từ PapersWithCode → check: stars, last commit, issues, requirements.txt | Repo health |
| 5 | Dataset catalog | HF Datasets + Google Dataset Search + Kaggle: "vietnamese NER" → license, size, quality | Dataset comparison |
| 6 | Benchmark leaderboard | PapersWithCode leaderboard + HF leaderboard → current SOTA | SOTA table |
| 7 | Expert finder | Authors top papers → Google Scholar profile → email/affiliation → ORCID | Expert contact list |
| 8 | Map export | Interactive graph (Graphistry/Neo4j) + Markdown report | Literature map |

**Cách biết đã đủ:** Map covers 90% relevant papers, reproducibility verified for top 5, experts contacted
**Cạm bẫy:**
- Semantic Scholar API rate limit
- Code reproducibility: nhiều repo abandoned - check last commit
- **Compliance:** Academic fair use

---

## RECIPE 15: LOCAL RESEARCH OS DEPLOY (One-Command Stack)
**Bối cảnh:** Cần ngay hạ tầng research 0đ/tháng: search + archive + AI + threat intel + orchestration
**Mục tiêu:** `docker compose up -d` → all services healthy

| Bước | Hành động | Công cụ | Đầu ra |
|------|-----------|---------|--------|
| 1 | Clone repo | `git clone https://github.com/ana-research/local-research-os.git` | Source code |
| 2 | Config | `cp .env.example .env` → edit API keys (optional: Shodan, Censys, HF, OpenAI) | Config ready |
| 3 | Deploy | `docker compose up -d` | 15 containers starting |
| 4 | Health check | Script check: SearXNG /whoogle /archivebox /ollama /meilisearch /qdrant /misp /spiderfoot /n8n /grafana | All green |
| 5 | Smoke test | Search "test" trên SearXNG, ArchiveBox capture example.com, Ollama generate "hello" | Tests pass |
| 6 | Import workflows | n8n import due_diligence.json, fact_check.json, competitor_monitor.json | Workflows ready |
| 7 | Dashboard | Grafana import dashboards: search_performance, archive_stats, threat_intel, system | Dashboards live |

**Cách biết đã đủ:** 15/15 services healthy, smoke tests pass, workflows importable, dashboards show data
**Cạm bẫy:**
- RAM: cần 16GB+ cho Ollama + MISP + OpenCTI + Qdrant
- Storage: 100GB+ cho ArchiveBox WARC + MISP + models
- First Ollama pull model mất thời gian (qwen2.5:7b ~4.7GB)
- **Compliance:** Entirely local, zero cloud dependency

---

## TÓM T��T 15 RECIPES THEO PRIORITY

| Priority | Recipe | Use Case | Budget | Effort |
|----------|--------|----------|--------|--------|
| **P0** | 15. Local Research OS Deploy | Foundation | 0đ | 1 tuần |
| **P0** | 1. Evidence-Grade Archive | Legal evidence | 0đ | 1 ngày |
| **P0** | 3. VN Company 360 DD | Due diligence | 0đ (browser) | 2 tuần (MCP dev) |
| **P0** | 6. VN Video Transcript Scale | Market research | 0đ (local GPU) | 2 tuần |
| **P0** | 10. Threat Intel Daily Digest | SOC | 0đ | 2 tuần |
| **P1** | 2. Batch Archive + Monitor | Compliance | 0đ | 1 tuần |
| **P1** | 4. Semantic Code Search | Engineering | 0đ | 1 tuần |
| **P1** | 5. API Breaking Change | DevOps | 0đ | 3 ngày |
| **P1** | 7. Video Evidence Verify | Journalism/Legal | 0đ | 1 tuần |
| **P1** | 8. Dataset License + PII | ML Ops | 0đ | 1 tuần |
| **P1** | 9. Local Breach Check | Privacy-first sec | 0đ | 3 ngày |
| **P1** | 11. Regulatory Tracking VN | Compliance | 0đ | 2 tuần |
| **P2** | 12. Competitor Monitoring | Business Intel | <$50 | 2 tuần |
| **P2** | 13. Fact-Check Pipeline | Journalism | 0đ | 2 tuần |
| **P2** | 14. Academic Literature Map | Research | 0đ | 2 tuần |
