# OUTPUT 5: PH�� L��C - T16/T17
## 5a. Stacks | 5b. Excluded | 5c. GAP List | 5d. Review Schedule

**Ngày biên soạn:** 2026-08-14

---

## 5a. STACK Đ�� XU��T THEO 3 M��C NGÂN SÁCH

### TIER 0: FREE ONLY (0đ/tháng) - "BOSS STARTUP STACK"
**Triển khai:** Tuần 1 | **Mục tiêu:** 80% capability với $0

| Layer | Tools (Free Tier) | Setup | Notes |
|-------|-------------------|-------|-------|
| **Search Engine** | SearXNG (self-host) + Whoogle + Brave Search API (2000/mo) | Docker compose | No API key needed for SearXNG/Whoogle |
| **Search API (RAG)** | Tavily (1000/mo) + Exa (1000/mo) + Jina AI (free) + SerpAPI (100/mo) | API keys | Rotate keys for higher volume |
| **Archive/Capture** | ArchiveBox + SingleFile + changedetection.io | Docker | Full capture + diff monitoring |
| **Scrape/Extract** | Crawl4AI + Firecrawl (free tier) + Jina Reader + yt-dlp | Python/Node | Best open source extractors |
| **Deep Research** | LangGraph + CrewAI + Ollama (qwen2.5:7b, nomic-embed-text) | Local GPU/CPU | Full local, no cloud |
| **ASR/Transcript** | faster-whisper + Whisper.cpp + WhisperX | Local | GPU accelerated |
| **Code Search** | SeaGOAT + AST-grep + ripgrep | Local | Semantic + structural code search |
| **Vector/Full-text** | Qdrant + Meilisearch + PostgreSQL + Redis | Docker | Production-grade stack |
| **VN Specific** | Custom Playwright scrapers (GDT, Tòa án, NOIP, Voz, Tinhte) | Custom | Priority: GDT MST → VBPL → Court |
| **Methodology (T16/T17)** | **8 Custom Skills** (build Phase 1-3) | Python/Ollama | Core intelligence layer |

**Estimated Monthly Cost:** 0đ (all self-hosted on existing VPS/local)
**Hardware:** VPS 8GB RAM + 4 vCPU + 200GB SSD (~$20-30/mo if no existing server)

---

### TIER 1: UNDER 50 USD/tháng - "PROFESSIONAL STACK"
**Triển khai:** Tuần 2-4 | **Mục tiêu:** Production reliability + higher limits

| Layer | Upgrade from Tier 0 | Cost | Justification |
|-------|---------------------|------|---------------|
| **Search API** | Tavily Pro ($30/mo) + Exa Pro ($20/mo) | ~$50 | Higher limits, priority, advanced features |
| **LLM** | Ollama + OpenRouter (fallback) | ~$10 | Cloud fallback for large context |
| **Monitoring** | n8n Cloud ($20) or self-host | $0-20 | Workflow automation |
| **Archive** | ArchiveBox + Wayback Machine API | $0 | Enterprise archive |
| **VN Legal** | VBPL API (if available) + Thuvienphapluat Pro | ~$10 | Faster, more reliable |
| **Translation** | DeepL API Free (500k chars) | $0 | Better VN���EN legal/medical |

**Total: ~$50-70/mo** (can trim to <$50 by self-hosting n8n, using free tiers)

---

### TIER 2: UNDER 200 USD/tháng - "ENTERPRISE STACK"
**Triển khai:** Tuần 4-8 | **Mục tiêu:** Team collaboration + compliance + scale

| Layer | Tools | Cost | Justification |
|-------|-------|------|---------------|
| **Search API** | Tavily Team + Exa Team + SerpAPI Business | ~$100 | Team seats, high volume, SLA |
| **Systematic Review** | Covidence Team ($300/yr ≈ $25/mo) | ~$25 | Team collaboration, audit trail |
| **Legal Research** | Westlaw/LexisNexis (if justified) | ~$100+ | KeyCite/Shepard's - only if ROI clear |
| **Expert Network** | GLG/AlphaSights/Dialect (per call) | Variable | $500-2000/call - use sparingly |
| **Alt Data** | Satellite, credit card, web scrape APIs | ~$50 | Investment DD, competitive intel |
| **Threat Intel** | MISP Cloud / OpenCTI + feeds | ~$20 | Automated intel sharing |
| **Compliance** | VN Regulatory Tracker Pro + Legal DB | ~$30 | Automated compliance evidence |

**Total: ~$200-250/mo** (modular - pick needed components)

---

## 5b. DANH SÁCH ĐÃ LO��I + L�� DO (EXCLUDED LIST)

| Tên | Loại | Lý do loại | Nguồn thông tin |
|-----|------|------------|-----------------|
| **Sci-Hub / LibGen** | Paper access | **[VIOLATION]** - Vi phạm bản quyền, trái pháp luật | Zero-Trust compliance gate |
| **Z-Library / Anna's Archive** | Book/paper access | **[VIOLATION]** - Vi phạm bản quyền | Zero-Trust compliance gate |
| **Hunter.io (free tier exhausted)** | Email finder | **DEAD FREE** - Free tier too limited (25/mo), paid only | V2 Community verification |
| **Voila Norbert** | Email finder | **PAID ONLY** - No meaningful free tier | V2 Community verification |
| **RocketReach** | Contact finder | **PAID ONLY** - Free tier negligible | V2 Community verification |
| **Clearbit (free)** | Enrichment | **DEPRECATED** - Free tier ended 2023 | V1 Official check |
| **FullContact** | Enrichment | **PAID ONLY** | V1 Official check |
| **Pipl** | People search | **SHUTDOWN** - Acquired, API closed 2022 | V2 Community |
| **Spokeo / Whitepages** | People search | **[STALKERWARE]** - Doxxing risk, privacy violation | Compliance gate |
| **TruePeopleSearch** | People search | **[STALKERWARE]** - Personal info broker | Compliance gate |
| **FamilyTreeNow** | People search | **[STALKERWARE]** - Personal info broker | Compliance gate |
| **Intelligence X (free)** | OSINT search | **LIMITED** - Free tier too restricted | V2 Community |
| **SpiderFoot HX (free)** | OSINT automation | **LIMITED** - Free version lacks modules | V2 Community |
| **Maltego CE (free)** | Graph analysis | **LIMITED** - 12 entities/transform limit | V2 Community |
| **Shodan (free)** | IoT search | **LIMITED** - 50 results, no filters | V2 Community |
| **Censys (free)** | Cert/IoT search | **LIMITED** - 250 queries/mo, limited fields | V2 Community |
| **ZoomEye (free)** | Cyberspace search | **CHINESE** - Language barrier, ToS unclear | V2 Community |
| **FOFA (free)** | Chinese search | **CHINESE** - Language barrier, ToS unclear | V2 Community |
| **GreyNoise (free)** | Internet scanner | **LIMITED** - Community limited | V2 Community |
| **URLScan.io (free)** | URL scanner | **LIMITED** - Rate limited, no private scans | V2 Community |
| **Hybrid Analysis (free)** | Malware sandbox | **LIMITED** - Rate limited | V2 Community |
| **Any.Run (free)** | Malware sandbox | **LIMITED** - Public submissions only | V2 Community |
| **Joe Sandbox (free)** | Malware sandbox | **LIMITED** - Limited free | V2 Community |
| **VirusTotal (free)** | Multi-AV | **LIMITED** - 4 req/min, no API bulk | V2 Community |
| **AlienVault OTX (free)** | Threat intel | **LIMITED** - Basic only | V2 Community |
| **MISP (self-host)** | Threat sharing | **KEPT** - Self-hosted, free, powerful | V1 Official |
| **OpenCTI (self-host)** | Threat platform | **KEPT** - Self-hosted, free | V1 Official |
| **YARA (tool)** | Pattern matching | **KEPT** - Tool, not search infra | V1 Official |
| **Sigma (rules)** | Detection rules | **KEPT** - Rules, not search infra | V1 Official |
| **Hayabusa** | Event log analysis | **KEPT** - Tool, not search infra | V1 Official |
| **Chainsaw** | Event log analysis | **KEPT** - Tool, not search infra | V1 Official |
| **EZTools** | VN tax lookup | **DEPRECATED** - Unofficial, unreliable | V3 Niche check |
| **TraCuuThue.com** | VN tax lookup | **UNOFFICIAL** - Not government source | V3 Niche check |
| **Luật Việt Nam (app)** | VN legal | **UNOFFICIAL** - Aggregator, verify VBPL | V3 Niche check |
| **Data.gov.vn** | VN open data | **DEAD** - Connection failed, likely shutdown | V5 Verification |
| **OSINT Curriculum (main site)** | OSINT resource | **ERROR** - Site error, use GitHub repo | V5 Verification |
| **ICD 203/206 (old URLs)** | Intel directives | **404** - Moved to new DNI page | V5 Verification |
| **Google Search Operators (old URL)** | Search guide | **404** - URL changed | V5 Verification |
| **ISO Standards (catalog)** | Standards | **BROWSER_OK** - 403 HTTP, works in browser | V5 Verification |
| **Voz.vn (HTTP)** | VN forum | **BROWSER_OK** - 403 HTTP, needs login | V5 Verification |
| **VBPL (HTTP)** | VN legal | **BROWSER_OK** - 403 HTTP, needs Playwright | V5 Verification |
| **Tòa án Tối cao (HTTP)** | VN court | **BROWSER_OK** - Connection issues, needs browser | V5 Verification |
| **GDT MST (HTTP)** | VN tax | **BROWSER_OK** - Connection issues, needs browser | V5 Verification |

**Tổng loại: 40+ mục** - Chủ yếu: vi phạm compliance, died/limited free tier, unofficial/unreliable

---

## 5c. GAP LIST - NHU C��U CH��A CÓ C��NG C�� ĐÁP ��NG (25 GAPS)

### P0 - BUILD FIRST (High Value, Feasible - 7 gaps)

| # | Gap | Skill | Effort | Value |
|---|-----|-------|--------|-------|
| G9 | **Red Team / Devil's Advocate Prompt Library** | disconfirmation-engine (2) | 2 tuần | HIGH |
| G13 | **Disconfirmation Query Generator** | disconfirmation-engine (2) | 2 tuần | HIGH |
| G14 | **Language Pivot Optimizer** | language-pivot-optimizer (3) | 3 tuần | HIGH |
| G19 | **Link Rot Monitor for Evidence Base** | anti-pattern-scanner (4) + ArchiveBox | 1 tuần | HIGH |
| G24 | **VN Regulatory Change Tracker with Diff** | vn-regulatory-tracker (6) | 4 tuần | EXTREME |
| G11 | **Methodology-to-Tool Mapper** | research-methodology-mapper (1) | 4 tuần | EXTREME |
| G12 | **Saturation Detector (Auto-Stop Signal)** | saturation-detector (8) | 3 tuần | HIGH |

### P1 - CORE INFRASTRUCTURE (High Value, Medium Effort - 11 gaps)

| # | Gap | Skill | Effort | Value |
|---|-----|-------|--------|-------|
| G1 | **VN Legal Citation Verifier (KeyCite-VN)** | citation-verifier (5) | 6 tuần | EXTREME |
| G7 | **ACH Automation Engine** | research-methodology-mapper (1) + ACH | 3 tuần | HIGH |
| G16 | **Real-time Anti-Pattern Scanner** | anti-pattern-scanner (4) | 4 tuần | EXTREME |
| G17 | **Source Credibility Scoring API** | anti-pattern-scanner (4) + citation-verifier (5) | 4 tuần | EXTREME |
| G18 | **AI-Hallucination Citation Verifier** | citation-verifier (5) + anti-pattern-scanner (4) | 3 tuần | EXTREME |
| G21 | **Evidence Synthesis Engine** | evidence-synthesis-engine (7) | 6 tuần | EXTREME |
| G25 | **VN Entity Resolution Engine** | (Separate skill) | 8 tuần | EXTREME |
| G8 | **Assumption Register with Decay Tracking** | evidence-synthesis-engine (7) | 3 tuần | HIGH |
| G10 | **Indicator Development & Monitoring Dashboard** | vn-regulatory-tracker (6) + monitoring | 3 tuần | HIGH |
| G15 | **Citation Chaining Automation** | citation-verifier (5) + evidence-synthesis-engine (7) | 3 tuần | HIGH |
| G20 | **SEO Farm / Content Mill Detector** | anti-pattern-scanner (4) | 2 tuần | HIGH |

### P2 - SPECIALIZED (Domain-specific - 7 gaps)

| # | Gap | Skill | Effort | Value |
|---|-----|-------|--------|-------|
| G2 | **Cross-Jurisdiction Citation Map** | citation-verifier (5) | 4 tuần | HIGH |
| G3 | **Legislative History Tracker VN** | vn-regulatory-tracker (6) | 3 tuần | HIGH |
| G4 | **GRADE-VN Framework** | evidence-synthesis-engine (7) | 4 tuần | HIGH |
| G5 | **VN Grey Literature Quality Rubric** | evidence-synthesis-engine (7) | 2 tuần | MEDIUM |
| G6 | **Automated Risk of Bias Detection** | anti-pattern-scanner (4) + synthesis (7) | 4 tuần | HIGH |
| G22 | **Living Research Document Platform** | (Obsidian plugin) | 4 tuần | MEDIUM |
| G23 | **Cross-Project Methodology Learning** | methodology-mapper (1) + synthesis (7) | 3 tuần | MEDIUM |

---

### GAP SUMMARY STATS

| Category | Count | P0 | P1 | P2 |
|----------|-------|----|----|----|
| Citation/Legal | 3 | 0 | 1 | 2 |
| Evidence Grading | 3 | 0 | 1 | 2 |
| Hypothesis Testing | 4 | 1 | 2 | 1 |
| Search/Saturation | 5 | 3 | 2 | 0 |
| Anti-Pattern/Credibility | 5 | 2 | 3 | 0 |
| Synthesis/KM | 3 | 0 | 1 | 2 |
| Vietnam-Specific | 2 | 1 | 1 | 0 |
| **TOTAL** | **25** | **7** | **11** | **7** |

**Top 3 Highest ROI Gaps to Build First:**
1. **G24 - VN Regulatory Tracker** (EXTREME value, 4 weeks, unlocks VN compliance automation)
2. **G11 - Methodology Mapper** (EXTREME value, 4 weeks, "GPS for Research" - helps all other work)
3. **G1 - VN Citation Verifier** (EXTREME value, 6 weeks, solves VN legal research biggest pain)

---

## 5d. L��CH KI��M TRA L��I (REVIEW SCHEDULE)

### High Volatility (Check Monthly)
| Component | Check Frequency | What to Verify | Automation |
|-----------|----------------|----------------|------------|
| **Search API free tiers** | Monthly | Limits, pricing, ToS changes | API health check |
| **VN Government sites** | Monthly | Accessibility, structure changes, new features | Playwright smoke test |
| **VBPL / Tòa án / GDT / Công báo** | Weekly during legislative session | New laws, UI changes | vn-regulatory-tracker (Skill 6) |
| **SaaS tool pricing/ToS** | Quarterly | Free tier limits, data policies | Manual review |
| **OSINT tool status** | Monthly | Dead/alive, API changes | Community monitoring |

### Medium Volatility (Check Quarterly)
| Component | Check Frequency | What to Verify |
|-----------|----------------|----------------|
| **Methodology frameworks** | Quarterly | New versions (PRISMA, Cochrane, GRADE, ICD) |
| **Practitioner blogs** | Quarterly | New posts, methodology updates |
| **VN community platforms** | Quarterly | Voz/Tinhte policy, access changes |
| **Academic databases** | Quarterly | Access changes, new features |
| **Legal databases** | Quarterly | CourtListener, GovInfo updates |

### Low Volatility (Check Yearly)
| Component | Check Frequency | What to Verify |
|-----------|----------------|----------------|
| **International standards** | Yearly | ISO, NIST updates |
| **Core frameworks** | Yearly | ICD, PRISMA, Cochrane major revisions |
| **Skill codebase** | Yearly | Dependencies, model updates, performance |
| **Compliance landscape** | Yearly | NĐ-13, Luật An ninh mạng, Luật Dữ liệu updates |

---

### AUTOMATED HEALTH CHECKS (via Skills)

| Skill | Health Check | Frequency | Alert If |
|-------|--------------|-----------|----------|
| **vn-regulatory-tracker** | Source accessibility | Daily | Any source down > 24h |
| **citation-verifier** | API health (DOI, Crossref, OpenAlex) | Hourly | API error rate > 5% |
| **anti-pattern-scanner** | Model performance | Weekly | False positive rate > 20% |
| **saturation-detector** | Calibration | Per project | Recommendation accuracy < 70% |
| **evidence-synthesis-engine** | Weighting validation | Per project | Expert review discrepancy > 30% |
| **language-pivot-optimizer** | Translation quality | Monthly | VN legal/medical term accuracy < 90% |
| **disconfirmation-engine** | Query effectiveness | Per project | Disconfirmation yield < 10% |
| **research-methodology-mapper** | KB freshness | Monthly | Framework version outdated |

---

### REVIEW PROCESS

**Monthly (30 phút):**
1. Run automated health checks dashboard
2. Check VN gov site accessibility (manual browser test)
3. Review API usage vs limits
4. Update skill KB if framework updates

**Quarterly (2 giờ):**
1. Full excluded list review - any tools revived?
2. Gap list re-prioritization based on pain points
3. Stack cost optimization
4. Skill performance review (accuracy, speed, utility)

**Yearly (4 giờ):**
1. Complete methodology framework audit
2. Compliance landscape deep review
3. Skill architecture review - refactor/consolidate?
4. Strategic direction: new domains, new capabilities

---

**OUTPUT 5 HOÀN THÀNH - 5A STACKS, 5B EXCLUDED, 5C GAPS, 5D SCHEDULE**
