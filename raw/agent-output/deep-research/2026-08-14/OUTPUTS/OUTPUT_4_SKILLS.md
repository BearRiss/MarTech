# OUTPUT 4: B�� SKILL HERMES Đ�� XU��T (SKILLS SPECIFICATION)
## T11-T15: 10 Skills độc lập, vận hành được

**Ngày biên soạn:** 2026-08-14  
**Tổng:** 10 Skills (6 Cài ngay + 4 Tự viết)  
**Mỗi skill:** Tên, Trigger, Input, Process, Dependencies, Output criteria, Stop criteria, Compliance

---

## SKILL 1: archive-capture-verify
**Tên:** Archive Capture & Verification  
**Phân loại:** **CÀI Đ��T NGAY**  
**Priority:** P0  
**Mô tả kích hoạt:** Khi cần lưu trữ bất biến (evidence-grade) một trang web, PDF, bài báo, hoặc tìm bản cache của trang đã chết

### Specification
```yaml
name: archive-capture-verify
version: 1.0.0
description: "Evidence-grade web archiving with verification and indexing"
trigger:
  - "archive this URL"
  - "capture evidence for legal"
  - "find cached version of dead link"
  - "monitor website changes"
input_schema:
  type: object
  properties:
    urls:
      type: array
      items: {type: string, format: uri}
      minItems: 1
    mode:
      type: string
      enum: [single, batch, monitor]
      default: single
    capture_type:
      type: string
      enum: [full, text-only, screenshot]
      default: full
    redundant_snapshot:
      type: boolean
      default: true
  required: [urls]
process:
  - step: 1
    name: router
    action: "Select engine based on mode and capture_type"
    tools: [ArchiveBox, SingleFile, Monolith, waybackpy]
  - step: 2
    name: capture
    action: "Run selected engine, save WARC/HTML + metadata"
    tools: [ArchiveBox, SingleFile, Monolith]
  - step: 3
    name: verify
    action: "Compare hash with Archive.today/Wayback if redundant"
    tools: [waybackpy, Archive.today scrape]
  - step: 4
    name: index
    action: "Index in Meilisearch for full-text search"
    tools: [Meilisearch]
  - step: 5
    name: alert
    action: "If monitor mode, setup changedetection.io webhook"
    tools: [changedetection.io]
    condition: "mode == 'monitor'"
dependencies:
  required:
    - ArchiveBox (Docker)
    - SingleFile (npm)
    - Meilisearch (Docker)
  optional:
    - changedetection.io (Docker)
    - waybackpy (pip)
output_criteria:
  - "WARC/HTML file + metadata JSON per URL"
  - "SHA256 hash recorded for integrity"
  - "Indexed in Meilisearch (searchable)"
  - "Redundant snapshot on Archive.today/Wayback (if enabled)"
  - "Change alert configured (if monitor mode)"
stop_criteria:
  - "Single: 1 URL captured and verified"
  - "Batch: All URLs in list processed"
  - "Monitor: Until user stops (daemon)"
compliance:
  - "[CH�� D��NG PH��NG TH��] - Chỉ archive public content hoặc có quyền"
  - "[ToS-RISK] - Không archive đăng nhập required, paywall bypass"
  - "VN: Không archive dữ liệu cá nhân theo NĐ-13/2023"
```

---

## SKILL 2: vn-entity-360-search
**Tên:** Vietnam Entity 360° Search  
**Phân loại:** **T�� VI��T** (Cần 7 MCP servers VN)  
**Priority:** P0  
**Mô tả kích hoạt:** Khi cần due diligence toàn diện một tổ chức/cá nhân tại VN (MST, tên công ty, người đại diện)

### Specification
```yaml
name: vn-entity-360-search
version: 1.0.0
description: "Comprehensive VN entity due diligence via MCP chain"
trigger:
  - "due diligence công ty VN"
  - "tra cứu MST toàn diện"
  - "kiểm tra đối tác VN"
  - "company 360 VN"
input_schema:
  type: object
  properties:
    identifier:
      type: string
      description: "MST (10-13 số) hoặc tên công ty hoặc tên người"
    scope:
      type: string
      enum: [basic, full, custom]
      default: full
    custom_sources:
      type: array
      items: {type: string}
      description: "Custom source list nếu scope=custom"
  required: [identifier]
process:
  - step: 1
    name: resolve
    action: "Normalize input → MST chính xác via GDT fuzzy match"
    mcp: vn-gdt-mcp
  - step: 2
    name: parallel_fetch
    action: "Song song 8+ nguồn qua MCP chain"
    parallel: true
    mcps:
      - vn-gdt-mcp: "Đăng ký kinh doanh, trạng thái"
      - vn-court-mcp: "Vụ án, tiền án, tiền lệ"
      - vn-penalty-mcp: "Xử phạt hành chính (PDF scrape + NER)"
      - vn-noip-mcp: "Thương hiệu, sáng chế, thiết kế"
      - vn-landinfo-mcp: "Quy hoạch, giá đất, lô đất"
      - vn-finance-mcp: "Tài chính (Cafef/Vietstock/FiinPro)"
      - vn-news-mcp: "Báo chí + Voz/Tinhte mentions"
      - vn-related-mcp: "Người liên quan (cổ đông, giám đốc, công ty con)"
  - step: 3
    name: merge_dedupe
    action: "Entity resolution by MST+tên+địa chỉ → unified profile"
  - step: 4
    name: risk_score
    action: "Rule-based scoring: vụ án(30) + xử phạt(20) + nợ(25) + news(15) + network(10)"
  - step: 5
    name: evidence_capture
    action: "ArchiveBox capture key pages cho evidence bundle"
    mcp: archive-capture-verify
  - step: 6
    name: network_graph
    action: "Recursive 1-level: người liên quan, công ty con, địa chỉ chung"
dependencies:
  required_mcps:
    - vn-gdt-mcp (Playwright + GDT)
    - vn-court-mcp (Playwright + OCR)
    - vn-penalty-mcp (PDF parse + NER)
    - vn-noip-mcp (Playwright)
    - vn-landinfo-mcp (Playwright)
    - vn-finance-mcp (API + scrape)
    - vn-news-mcp (RSS + Playwright Voz/Tinhte/VnExpress)
    - vn-related-mcp (recursive entity resolution)
  tools:
    - ArchiveBox (evidence)
    - Meilisearch (index)
    - NetworkX/Graphistry (graph)
output_criteria:
  - "Unified entity profile (JSON + Markdown)"
  - "Evidence snapshots (WARC) per critical source"
  - "Risk score 0-100 with breakdown"
  - "Timeline sự kiện (đăng ký, thay đổi, vụ án, xử phạt, mention)"
  - "Network graph: công ty con, người liên quan, địa chỉ chung"
stop_criteria:
  - "Basic: 5 core sources done"
  - "Full: 8+ sources + recursive 1-level done"
  - "Timeout: 5 minutes (parallel fetch)"
compliance:
  - "[NĐ-13/2023-VN] - Dữ liệu cá nhân chỉ dùng purpose-limited"
  - "[C��N UỶ QUY��N] - DD cần sự đồng ý bằng văn bản"
  - "[CH�� D��NG PH��NG TH��] - Không dùng cho marketing/spam"
```

---

## SKILL 3: semantic-code-search
**Tên:** Semantic Code Search (Local-First, Multi-Repo)  
**Phân loại:** **CÀI Đ��T NGAY**  
**Priority:** P0  
**Mô tả kích hoạt:** Khi cần tìm code theo ý nghĩa (không phải từ khóa) trong nhiều repo private/local

### Specification
```yaml
name: semantic-code-search
version: 1.0.0
description: "Local-first semantic + structural code search across repos"
trigger:
  - "tìm code theo ý nghĩa"
  - "semantic code search"
  - "search pattern across repos"
input_schema:
  type: object
  properties:
    query:
      type: string
      description: "Natural language query: 'retry with exponential backoff for HTTP'"
    scope:
      type: array
      items: {type: string}
      description: "Local paths or Git repo URLs"
    languages:
      type: array
      items: {type: string}
      default: [python, javascript, typescript, go, rust]
    top_k:
      type: integer
      default: 10
  required: [query, scope]
process:
  - step: 1
    name: index
    action: "SeaGOAT index all code files in scope (incremental)"
    tools: [SeaGOAT]
    condition: "index not fresh"
  - step: 2
    name: structural_filter
    action: "AST-grep pattern matching for structural queries"
    tools: [AST-grep]
  - step: 3
    name: semantic_search
    action: "Vector similarity search on embeddings"
    tools: [SeaGOAT]
  - step: 4
    name: hybrid_rank
    action: "Combine BM25(0.3) + Vector(0.5) + AST(0.2)"
  - step: 5
    name: context_expand
    action: "Expand ±20 lines, import chain, test files"
  - step: 6
    name: export
    action: "Format for LLM context (token budget aware)"
dependencies:
  required:
    - SeaGOAT (pip)
    - AST-grep/sg (cargo)
    - ripgrep/rg (cargo)
    - Qdrant/Chroma (vector DB - optional, SeaGOAT has built-in)
  optional:
    - Semble (token-efficient agent search)
    - universal-ctags (symbol index)
output_criteria:
  - "Top-k results ranked by hybrid relevance"
  - "Each result: file:line, snippet, context, similarity score"
  - "Structured pattern matches (AST-grep) separated"
  - "Exportable to LLM context with token count"
stop_criteria:
  - "Top-k results returned (default 10)"
  - "Confidence threshold > 0.7"
  - "Token budget exhausted (if feeding to LLM)"
compliance:
  - "[CH�� D��NG PH��NG TH��] - Chỉ search code có quyền truy cập"
  - "Local-first: Không gửi code lên cloud"
```

---

## SKILL 4: vn-video-transcript-pipeline
**Tên:** VN Video Transcript Pipeline at Scale  
**Phân loại:** **T�� VI��T** (Orchestration)  
**Priority:** P0  
**Mô tả kích hoạt:** Khi cần transcript + search + tóm tắt hàng loạt video VN (YouTube, TikTok, Reels, Facebook)

### Specification
```yaml
name: vn-video-transcript-pipeline
version: 1.0.0
description: "Batch video transcript + diarization + topic segmentation + semantic search"
trigger:
  - "transcript hàng loạt video"
  - "video search VN"
  - "youtube tiktok transcript batch"
input_schema:
  type: object
  properties:
    source:
      type: object
      properties:
        type:
          type: string
          enum: [urls, channel, playlist, hashtag, search]
        value:
          type: string
      required: [type, value]
    language:
      type: string
      enum: [vi, en, auto]
      default: vi
    output_format:
      type: string
      enum: [jsonl, markdown, srt, vtt]
      default: jsonl
    features:
      type: array
      items: {type: string, enum: [diarization, topic_segment, summary, vector_index]}
      default: [diarization, topic_segment, summary, vector_index]
  required: [source]
process:
  - step: 1
    name: discover
    action: "yt-dlp discover URLs from source"
    tools: [yt-dlp]
  - step: 2
    name: download_audio
    action: "yt-dlp batch download WAV audio"
    tools: [yt-dlp]
    parallel: true
  - step: 3
    name: asr_batch
    action: "faster-whisper (CPU) / Whisper.cpp (GPU) batch ASR"
    tools: [faster-whisper, Whisper.cpp]
    parallel: true
  - step: 4
    name: diarization
    action: "WhisperX speaker diarization (if enabled)"
    tools: [WhisperX]
    condition: "diarization in features"
  - step: 5
    name: topic_segment
    action: "LLM (Ollama) topic segmentation + per-segment summary"
    tools: [Ollama qwen2.5:7b]
    condition: "topic_segment in features"
  - step: 6
    name: vector_index
    action: "Embed segments → Qdrant/Chroma for semantic search"
    tools: [Qdrant, sentence-transformers]
    condition: "vector_index in features"
  - step: 7
    name: export
    action: "JSONL + Markdown report + search demo"
dependencies:
  required:
    - yt-dlp (pip)
    - faster-whisper (pip) / Whisper.cpp (cmake)
    - WhisperX (pip) - for diarization
    - Qdrant/Chroma (Docker) - vector DB
    - Ollama (local LLM) - topic segmentation
  optional:
    - PySceneDetect (visual scenes)
    - AssemblyAI/Deepgram API (cloud fallback)
output_criteria:
  - "Transcript >90% accuracy VN per video"
  - "Speaker diarization (if conversation)"
  - "Topic segments with summaries"
  - "Vector index for semantic search"
  - "Markdown report: metadata + transcript + summary + key quotes"
stop_criteria:
  - "All videos in list processed"
  - "Error rate > 20% → stop and report"
  - "GPU/CPU quota exhausted"
compliance:
  - "[ToS-RISK] - yt-dlp: respect robots.txt, rate limit, no commercial redistribution"
  - "[NĐ-13] - Không transcript video riêng tư/cá nhân không công khai"
  - "Chỉ dùng: nghiên cứu, báo chí, education, competitive intel public content"
```

---

## SKILL 5: video-evidence-verification
**Tên:** Video Evidence Verification  
**Phân loại:** **CÀI Đ��T NGAY** (Tools) / **T�� VI��T** (Pipeline)  
**Priority:** P1  
**Mô tả kích hoạt:** Khi cần kiểm chứng video bằng chứng: quay khi nào, ở đâu, có edit không, deepfake không

### Specification
```yaml
name: video-evidence-verification
version: 1.0.0
description: "Metadata + Chronolocation + Forensics + Deepfake detection pipeline"
trigger:
  - "verify video evidence"
  - "chronolocation video"
  - "deepfake detection"
  - "video forensics"
input_schema:
  type: object
  properties:
    video:
      type: string
      description: "Local file path or public URL"
    claim:
      type: object
      properties:
        claimed_time:
          type: string
          format: date-time
        claimed_location:
          type: object
          properties:
            lat: {type: number}
            lon: {type: number}
      description: "Claim to verify"
  required: [video]
process:
  - step: 1
    name: metadata_extract
    action: "ExifTool + ffprobe → creation_time, GPS, camera, software, timestamps"
    tools: [ExifTool, ffprobe]
  - step: 2
    name: keyframe_extract
    action: "ffmpeg I-frames + PySceneDetect scene changes"
    tools: [ffmpeg, PySceneDetect]
  - step: 3
    name: reverse_image_search
    action: "Keyframes → Yandex/Google Lens/TinEye/Bing Visual"
    tools: [Yandex Images, Google Lens, TinEye, Bing Visual]
    parallel: true
  - step: 4
    name: chronolocation
    action: "SunCalc sun position + shadow analysis vs claimed time/location"
    tools: [SunCalc]
  - step: 5
    name: forensics_ela
    action: "FotoForensics / Ghiro → Error Level Analysis, compression artifacts"
    tools: [FotoForensics, Ghiro]
  - step: 6
    name: deepfake_detect
    action: "Deepfake detection model (research only) → probability"
    tools: [DeepFakeDetector]
    condition: "model available"
  - step: 7
    name: corroboration
    action: "Weather API + Sentinel satellite + News same time/place"
    tools: [Weather API, Sentinel Hub]
  - step: 8
    name: verdict
    action: "Weighted verdict: CONSISTENT / INCONSISTENT / INCONCLUSIVE"
    tools: [Custom logic]
  - step: 9
    name: evidence_package
    action: "WARC + hash + all findings JSON + verdict"
dependencies:
  required:
    - ExifTool (brew)
    - ffmpeg/ffprobe (brew)
    - PySceneDetect (pip)
    - SunCalc (npm/web)
    - FotoForensics (web) / Ghiro (Docker)
  optional:
    - GeoSpy/Picarta API (AI geolocation)
    - Deepfake detection model
    - Weather API
    - Sentinel Hub
output_criteria:
  - "Metadata report (EXIF, ffprobe, timestamps)"
  - "Keyframe gallery with reverse search results"
  - "Chronolocation analysis (sun match/mismatch)"
  - "ELA/forensics report (tampering indicators)"
  - "Deepfake probability (if model run)"
  - "Overall verdict with confidence"
  - "Evidence package (WARC + hash + JSON report)"
stop_criteria:
  - "All 7 checks completed"
  - "Verdict reached (CONSISTENT/INCONSISTENT)"
  - "If INCONCLUSIVE → escalate to forensic expert"
compliance:
  - "[CH�� D��NG PH��NG TH��] - Chỉ verify video công khai hoặc có quyền"
  - "[GDPR/NĐ-13] - Không phân tích video cá nhân riêng tư"
  - "Kết quả không thể dùng làm bằng chứng duy nhất tại tòa"
```

---

## SKILL 6: threat-intel-vn-monitor
**Tên:** VN Threat Intelligence Monitor  
**Phân loại:** **T�� VI��T** (SpiderFoot modules + custom feeds)  
**Priority:** P0  
**Mô tả kích hoạt:** Cảnh báo sớm khi data leak VN, campaign APT targeting VN, infrastructure change đối thủ

### Specification
```yaml
name: threat-intel-vn-monitor
version: 1.0.0
description: "VN-focused threat intel: dark web, Telegram, infrastructure, vuln prioritization"
trigger:
  - "monitor threat intel VN"
  - "data leak alert VN"
  - "APT campaign tracking"
  - "infrastructure monitoring"
input_schema:
  type: object
  properties:
    watchlist:
      type: object
      properties:
        domains: {type: array, items: {type: string}}
        ip_ranges: {type: array, items: {type: string}}
        email_domains: {type: array, items: {type: string}}
        brands: {type: array, items: {type: string}}
        keywords_vn: {type: array, items: {type: string}}
    mode:
      type: string
      enum: [continuous, on-demand, daily-digest]
      default: daily-digest
    outputs:
      type: array
      items: {type: string, enum: [telegram, email, slack, misp, opencti, markdown]}
      default: [markdown, telegram]
  required: [watchlist]
process:
  - step: 1
    name: infrastructure_recon
    action: "Subfinder + Amass + crt.sh + Shodan/Censys free → new assets"
    tools: [Subfinder, Amass, crt.sh, Shodan, Censys]
    schedule: "continuous"
  - step: 2
    name: darkweb_telegram
    action: "Telethon userbot search VN keywords on channels + Ahmia/DarkSearch"
    tools: [Telethon, Ahmia, DarkSearch]
    schedule: "continuous"
  - step: 3
    name: breach_check
    action: "HIBP local dump k-anonymity check watchlist emails/domains"
    tools: [HIBP local]
    schedule: "daily"
  - step: 4
    name: threat_actor_tracking
    action: "OTX + Abuse.ch + MISP/OpenCTI → APT32/OceanLotus/APT41 IOCs, TTPs"
    tools: [OTX, Abuse.ch, MISP, OpenCTI]
    schedule: "daily"
  - step: 5
    name: vuln_prioritization
    action: "CISA KEV + EPSS + local honeypot → match watchlist tech stack"
    tools: [NVD, CISA KEV, EPSS]
    schedule: "daily"
  - step: 6
    name: synthesize_digest
    action: "Template Markdown: Exec summary + New assets + Leaks + IOCs + Vulns + APTs"
  - step: 7
    name: deliver
    action: "n8n webhook → outputs + STIX export → MISP/OpenCTI import"
    tools: [n8n, MISP, OpenCTI]
dependencies:
  required:
    - SpiderFoot (pip) - OSINT framework
    - theHarvester (pip) - passive recon
    - Subfinder/Amass (Go) - subdomain enum
    - Nuclei (Go) - vuln scanning
    - MISP/OpenCTI (Docker) - threat intel platform
    - Telethon/Pyrogram (pip) - Telegram userbot
    - HIBP dump (download) - local breach check
  optional:
    - IntelX API (paid)
    - Commercial threat feeds
output_criteria:
  - "Real-time alerts for high-severity (Telegram/Email)"
  - "Daily digest Markdown report"
  - "STIX bundles for MISP/OpenCTI import"
  - "VN Threat Actor KB updated"
stop_criteria:
  - "Daemon: vô hạn"
  - "On-demand: scan watchlist complete"
  - "Daily: digest delivered 6AM"
compliance:
  - "[CH�� D��NG PH��NG TH��] - TUY��T Đ��I chỉ monitor own assets / client authorized / public intel"
  - "Không active scan tanpa authorization"
  - "VN: Luật An ninh mạng 2018, NĐ-13/2023"
```

---

## SKILL 7: dataset-license-compliance
**Tên:** Dataset License & PII Compliance Checker  
**Phân loại:** **CÀI Đ��T NGAY**  
**Priority:** P1  
**Mô tả kích hoạt:** Trước khi dùng dataset cho training/commercial, cần verify license + PII + bias

### Specification
```yaml
name: dataset-license-compliance
version: 1.0.0
description: "Automated dataset license classification + PII detection + bias check"
trigger:
  - "check dataset license"
  - "dataset PII scan"
  - "dataset compliance"
input_schema:
  type: object
  properties:
    dataset:
      type: object
      properties:
        type: {type: string, enum: [local, huggingface, kaggle]}
        path_or_id: {type: string}
      required: [type, path_or_id]
    use_case:
      type: string
      enum: [research, commercial, public_release]
      default: research
  required: [dataset]
process:
  - step: 1
    name: fetch_metadata
    action: "Read README, LICENSE, dataset card, datapackage.json"
    tools: [huggingface_hub, kaggle CLI, local fs]
  - step: 2
    name: license_detect
    action: "SPDX parse → classify: permissive / copyleft / restrictive / unknown"
    tools: [SPDX tools, licensecheck]
  - step: 3
    name: pii_scan
    action: "Presidio analyzer sample 10k records: email, phone, ID, address, name, VN CCCD"
    tools: [Microsoft Presidio]
  - step: 4
    name: bias_check
    action: "Label distribution, demographic representation (if metadata)"
    condition: "metadata available"
  - step: 5
    name: dependency_trace
    action: "If derived dataset → trace upstream licenses"
  - step: 6
    name: verdict
    action: "Rules: UNKNOWN→DENY; RESTRICTIVE+commercial→DENY; PII>threshold→ALLOW_WITH_CONDITIONS"
  - step: 7
    name: mitigation
    action: "If ALLOW_WITH_CONDITIONS: Presidio anonymize + re-save"
    tools: [Presidio anonymizer]
    condition: "verdict == ALLOW_WITH_CONDITIONS"
dependencies:
  required:
    - Microsoft Presidio (pip: presidio-analyzer, presidio-anonymizer)
    - SPDX tools (pip)
    - huggingface_hub (pip)
    - kaggle CLI (pip)
    - licensecheck (Go)
output_criteria:
  - "License classification (SPDX ID + human readable)"
  - "PII findings (type, count, sample, confidence)"
  - "Verdict with reasoning"
  - "Mitigation steps (if applicable)"
stop_criteria:
  - "Analysis complete, verdict emitted"
compliance:
  - "[GDPR] - PII detection aligns with Art. 4 GDPR"
  - "[NĐ-13] - VN personal data categories (CCCD, BHXH, MST cá nhân)"
```

---

## SKILL 8: api-schema-diff-monitor
**Tên:** API Schema Change Detection & Diff  
**Phân loại:** **CÀI Đ��T NGAY**  
**Priority:** P1  
**Mô tả kích hoạt:** Theo dõi API public/partner có breaking change không (OpenAPI/GraphQL/gRPC)

### Specification
```yaml
name: api-schema-diff-monitor
version: 1.0.0
description: "Automated API schema diff + breaking change classification + alert"
trigger:
  - "monitor API changes"
  - "openapi diff"
  - "graphql schema diff"
  - "grpc breaking change"
input_schema:
  type: object
  properties:
    api_spec:
      type: object
      properties:
        type: {type: string, enum: [openapi, graphql, grpc]}
        url: {type: string, format: uri}
        auth: {type: object}
      required: [type, url]
    schedule:
      type: string
      enum: [daily, weekly, on-deploy]
      default: daily
    baseline:
      type: string
      description: "Path to baseline spec (first run = baseline)"
    consumer_registry:
      type: string
      description: "Optional: path to consumer registry for impact analysis"
  required: [api_spec]
process:
  - step: 1
    name: fetch_spec
    action: "Download current spec (with auth if needed)"
    tools: [curl, wget]
  - step: 2
    name: normalize
    action: "Convert to canonical OpenAPI 3.1 JSON / GraphQL SDL / Proto"
    tools: [openapi-normalize, graphql-schema-linter]
  - step: 3
    name: diff
    action: "Run appropriate diff tool"
    tools: 
      openapi: [openapi-diff, redocly]
      graphql: [graphql-schema-diff]
      grpc: [buf breaking]
  - step: 4
    name: classify
    action: "BREAKING / NON_BREAKING / DEPRECATION / NEW_FEATURE"
  - step: 5
    name: impact_analysis
    action: "If consumer registry → check affected consumers"
    condition: "consumer_registry provided"
  - step: 6
    name: alert
    action: "Webhook/Email/Slack with diff summary + migration guide"
    tools: [n8n, custom webhook]
  - step: 7
    name: archive
    action: "Versioned spec store (Git/S3) for history"
dependencies:
  required:
    - openapi-diff / @redocly/openapi-cli (npm)
    - graphql-schema-diff (npm)
    - buf (brew) - for gRPC/proto
  optional:
    - Postman/Newman (CLI) - API testing validation
    - n8n - workflow orchestration
output_criteria:
  - "Diff report (Markdown + JSON)"
  - "Breaking changes highlighted with migration guide"
  - "Versioned spec archive"
  - "Alert sent (if breaking change)"
stop_criteria:
  - "Diff complete, alert sent"
compliance:
  - "Chỉ check API public hoặc có authorization"
```

---

## SKILL 9: research-workflow-orchestrator
**Tên:** Research Workflow Orchestrator  
**Phân loại:** **T�� VI��T** (Orchestration layer)  
**Priority:** P0  
**Mô tả kích hoạt:** "Due diligence công ty X" → tự động chạy quy trình 20 bước → báo cáo

### Specification
```yaml
name: research-workflow-orchestrator
version: 1.0.0
description: "Natural language goal → DAG of skills → execute → synthesize → deliver"
trigger:
  - "due diligence ..."
  - "competitive intel ..."
  - "fact check ..."
  - "market research ..."
  - "threat assessment ..."
input_schema:
  type: object
  properties:
    goal:
      type: string
      description: "Natural language: 'Due diligence công ty ABC, MST 0101234567, focus legal + financial + reputation'"
    budget_tier:
      type: string
      enum: [free, under_50, under_200]
      default: free
    depth:
      type: string
      enum: [quick, standard, deep]
      default: standard
    output_format:
      type: array
      items: {type: string, enum: [markdown, pdf, json, warc_bundle]}
      default: [markdown, pdf, json]
  required: [goal]
process:
  - step: 1
    name: planner
    action: "LLM (Ollama qwen2.5:7b) parse goal → required skills + params + sequence"
    tools: [Ollama]
  - step: 2
    name: dag_build
    action: "Build dependency graph (parallel where possible)"
  - step: 3
    name: execute
    action: "Run each skill via Hermes tool calling / MCP"
    tools: [Hermes Agent, MCP Servers]
    parallel: true
  - step: 4
    name: checkpoint
    action: "Save intermediate results, resume capability"
    tools: [Redis/Postgres]
  - step: 5
    name: synthesize
    action: "LLM tổng hợp findings → executive summary + evidence pack"
    tools: [Ollama]
  - step: 6
    name: deliver
    action: "Generate outputs: Markdown + PDF + JSON + WARC evidence bundle"
available_skills:
  - archive-capture-verify
  - vn-entity-360-search
  - semantic-code-search
  - vn-video-transcript-pipeline
  - video-evidence-verification
  - threat-intel-vn-monitor
  - dataset-license-compliance
  - api-schema-diff-monitor
  - "+ T1-T10 skills (search, OSINT, academic, identity, media verify)"
dependencies:
  required:
    - n8n / LangGraph (workflow engine)
    - Hermes Agent (skill execution runtime)
    - MCP Servers (tool adapters)
    - Ollama qwen2.5:7b (local planner + synthesizer)
    - Meilisearch/Qdrant (knowledge index)
    - Redis/Postgres (state + checkpoint)
output_criteria:
  - "Executive summary (1 page)"
  - "Detailed findings per skill"
  - "Evidence package (WARC, screenshots, hashes)"
  - "Risk assessment + recommendations"
  - "Audit trail (what ran, when, cost, tokens)"
stop_criteria:
  - "All planned skills completed"
  - "Budget/time exhausted"
  - "User interrupt"
compliance:
  - "Inherits compliance from each sub-skill"
  - "Audit trail for compliance verification"
```

---

## SKILL 10: local-research-os
**Tên:** Local-First Research Operating System  
**Phân loại:** **CÀI Đ��T NGAY** (Docker Compose)  
**Priority:** **P0 (KEYSTONE)**  
**Mô tả kích hoạt:** One-command deploy toàn bộ hạ tầng research 0đ/tháng trên VPS/local

### Specification
```yaml
name: local-research-os
version: 1.0.0
description: "Complete local research stack: search, archive, AI, threat intel, orchestration"
trigger:
  - "deploy research stack"
  - "setup local research OS"
  - "install all tools"
input_schema:
  type: object
  properties:
    profile:
      type: string
      enum: [minimal, standard, full]
      default: standard
    gpu:
      type: boolean
      default: false
    api_keys:
      type: object
      properties:
        shodan: {type: string}
        censys: {type: string}
        huggingface: {type: string}
        openai: {type: string}
      description: "Optional API keys for enhanced features"
  required: []
process:
  - step: 1
    name: clone
    action: "git clone local-research-os repo"
  - step: 2
    name: config
    action: "cp .env.example .env → edit API keys"
  - step: 3
    name: deploy
    action: "docker compose up -d (profile-based)"
  - step: 4
    name: health_check
    action: "Verify all 15 services healthy"
  - step: 5
    name: smoke_test
    action: "Test SearXNG search, ArchiveBox capture, Ollama generate"
  - step: 6
    name: import_workflows
    action: "n8n import workflows: due_diligence, fact_check, competitor_monitor"
  - step: 7
    name: dashboard
    action: "Grafana import dashboards"
stack_services:
  search_archive:
    - searxng: "Metasearch (privacy)"
    - whoogle: "Google scrape (no JS)"
    - archivebox: "Web archive"
    - changedetection: "Change monitor"
  ai_ml:
    - ollama: "qwen2.5:7b, whisper, embedding models"
    - whisper-api: "faster-whisper REST API"
  data_index:
    - meilisearch: "Full-text search"
    - qdrant: "Vector DB"
    - postgres: "Relational (entity graph)"
    - redis: "Cache/queue"
  threat_intel:
    - misp: "Threat intel platform"
    - spiderfoot: "OSINT automation"
  orchestration:
    - n8n: "Workflow automation"
    - grafana: "Dashboards"
    - prometheus: "Metrics"
dependencies:
  required:
    - Docker + Docker Compose
    - Git
    - 16GB+ RAM (for Ollama + MISP + OpenCTI + Qdrant)
    - 100GB+ storage (ArchiveBox WARC + models + MISP)
output_criteria:
  - "All 15 services healthy (healthcheck pass)"
  - "SearXNG search working"
  - "ArchiveBox capturing test URL"
  - "Ollama model loaded (qwen2.5:7b)"
  - "n8n workflows importable"
  - "Grafana dashboards visible"
stop_criteria:
  - "Deploy complete, smoke tests pass"
compliance:
  - "Entirely local, zero cloud dependency"
  - "Data never leaves your infrastructure"
```

---

## SUMMARY: SKILL MATRIX

| # | Skill | Type | Priority | Dependencies | Est. Effort | Status |
|---|-------|------|----------|--------------|-------------|--------|
| 1 | archive-capture-verify | **CÀI NGAY** | P0 | Docker, ArchiveBox, Meilisearch | 1 tuần | Ready |
| 2 | vn-entity-360-search | **T�� VI��T** | P0 | 7 MCP servers VN | 8 tuần | **Core Value** |
| 3 | semantic-code-search | **CÀI NGAY** | P0 | SeaGOAT, AST-grep, Qdrant | 1 tuần | Ready |
| 4 | vn-video-transcript-pipeline | **T�� VI��T** | P0 | yt-dlp, faster-whisper, Qdrant, Ollama | 4 tuần | **Core Value** |
| 5 | video-evidence-verification | **CÀI NGAY** | P1 | ExifTool, ffmpeg, SunCalc, Ghiro | 2 tuần | Ready |
| 6 | threat-intel-vn-monitor | **T�� VI��T** | P0 | SpiderFoot, MISP, Telethon | 6 tuần | **Core Value** |
| 7 | dataset-license-compliance | **CÀI NGAY** | P1 | Presidio, SPDX, HF Hub | 1 tuần | Ready |
| 8 | api-schema-diff-monitor | **CÀI NGAY** | P1 | openapi-diff, graphql-diff, buf | 1 tuần | Ready |
| 9 | research-workflow-orchestrator | **T�� VI��T** | P0 | n8n/LangGraph, Hermes, all skills | 8 tuần | **Keystone** |
| 10 | local-research-os | **CÀI NGAY** | **P0** | Docker Compose (all containers) | **1 tuần** | **Foundation** |

**Deployment Order:**
1. **Tuần 1:** Skill 10 (local-research-os) → Foundation cho 6 skills khác
2. **Tuần 1-2:** Skill 1, 3, 5, 7, 8 (cài ngay) → Utilities
3. **Tuần 2-9:** Skill 2 (vn-entity-360) → MCP development (8 tuần)
4. **Tuần 3-6:** Skill 4 (video pipeline) → 4 tuần
5. **Tuần 3-8:** Skill 6 (threat intel) → 6 tuần
6. **Tuần 9-16:** Skill 9 (orchestrator) → tích hợp tất cả
