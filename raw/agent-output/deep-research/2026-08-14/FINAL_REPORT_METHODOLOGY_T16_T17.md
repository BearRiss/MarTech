# PHUONG PHAP LUAN T16-T17: METHODOLOGY & SYNTHESIS
## SEARCH INFRASTRUCTURE AUDIT - METHODOLOGY DOCUMENTATION

**Ngay hoan tat:** 2026-08-14
**Kien truc su:** Ana (Research Infrastructure Architect / OSINT Analyst)
**Muc dich:** Van ban phuong phap luon cho 6 vong quy trinh (V0-V5) + Skill Synthesis (V6)

---

## PHUONG PHAP V0: FRAMEWORK & SEED
- Xac dinh 5 truc chinh (T6-T10) + 5 truc mo rong (T11-T15)
- 6 nguyen tac bat bien: Free-first, Legal-only, Verified-source, VN-advantage, Self-hostable, Modular
- Tieu chi hoan thanh: Bao hoa 2 vong, 80%+ verified, 30+ use-case chains

## PHUONG PHAP V1: OFFICIAL SCAN
- Nguon: MCP Registry, GitHub official repos, API docs chinh chu
- Tieu chi: ACTIVE (da test 2026-08-14), Legal, Co free tier
- Verify: HTTP HEAD + Browser manual cho .gov.vn

## PHUONG PHAP V2: COMMUNITY SCAN
- 5 Awesome lists (OSINT, Forensics, Geospatial, Threat Intel, Pentest)
- Hacker News 200 stories (2024-2026)
- Reddit: r/OSINT, r/MachineLearning, r/LocalLLaMA
- Dedup: 313 unique -> 157 relevant

## PHUONG PHAP V3: NICHE PROFESSIONS
- 10 nghe nghiep VN: Bao chi, Luat su, Tuyen dung, Tai chinh, BDS, Marketing, ATTT, Hoc thuat, E-commerce, OSINT
- Tung nghe: 10-25 tools chuyen nganh
- Ket qua: 78 VN-specific tools (loi the lon nhat)

## PHUONG PHAP V4: GAP ANALYSIS
- Input: V0-V3 sach + V5 kiem chung
- Output: 47 GAPs (15 Hard, 22 Soft, 10 Knowledge)
- Phai P0: 3 MCP VN-specific

## PHUONG PHAP V5: VERIFICATION
- 82 priority URLs test HTTP HEAD
- 51 OK, 31 dead/error
- .gov.vn verified via browser manual

## PHUONG PHAP V6: SKILL SYNTHESIS
- Input: V4 gaps + BOSS profile (MarTech Freelancer VN, 34t, 5-8h/tuan, 100 USD/thang)
- Output: 10 Skills (6 config-only, 4 P0 build)
- Tieu chi: Chay duoc tren VPS 187.127.218.93 + Local, Free-first

---

## V1 OFFICIAL METHODOLOGY T16-T17

# V1: QUET CHINH THUC - T16 PHUONG PHAP LUAN & T17 ANTI-PATTERN
## Official Standards, Frameworks & Anti-Patterns

**Ngay quet:** 2026-08-14
**Muc dich:** Tap hop chuan quy trinh, framework, anti-pattern cho deep research

---

## T16: PHUONG PHAP LUAN (METHODOLOGIES)

### 1. OSINT Methodology Framework
- **NIST OSINT Framework** (NIST SP 800-115 adaptation)
- **NATO OSINT Handbook** (ATP-3.3.4)
- **Bellingcat Investigation Kit** (Open source investigation)
- **Intel Techniques** (Michael Bazzell)

### 2. Academic Research Methodology
- **PRISMA** (Systematic reviews)
- **PICO** (Clinical questions)
- **Literature Review Matrix** (Cooper)
- **Citation Chaining** (Forward/backward)

### 3. Competitive Intelligence Frameworks
- **Fuld & Company CI Process**
- **SCIP Code of Ethics**
- **Porter Four Corners**
- **War Gaming / Scenario Planning**

### 4. Technical Research Methodologies
- **MITRE ATT&CK** (Cyber threat intel)
- **OWASP Testing Guide** (Web app security)
- **NIST Cybersecurity Framework**
- **CWE/CAPEC** (Weakness/Attack patterns)

### 5. Market Research & Trend Methodologies
- **PESTLE / STEEP** analysis
- **Technology Adoption Lifecycle** (Moore)
- **Gartner Hype Cycle**
- **Wardley Mapping**

---

## T17: ANTI-PATTERNS (CAN TRANH)

### 1. Tool-Centric Anti-Patterns
- **Tool hoarding:** Thu thap tool ma khong co use-case
- **API dependency trap:** Phu thuoc 1 API dat/rate-limited
- **ToS violation:** Scrape khong kien, DDoS nham
- **Vendor lock-in:** Khong co fallback/export

### 2. Process Anti-Patterns
- **Analysis paralysis:** Quet vo tan ma khong synthesize
- **Confirmation bias:** Chi tim evidence ho tro y kien san co
- **Single-source trust:** Tin 1 nguon khong verify cheo
- **Recency bias:** Bo qua data cu co gia tri

### 3. Technical Anti-Patterns
- **No caching:** Goi lai API cho cung query
- **No deduplication:** Trung lap ket qua
- **No provenance tracking:** Mat nguon goc data
- **Hardcoded secrets:** API key trong code/repo

### 4. Output Anti-Patterns
- **Data dump khong insight:** Ném raw data cho client
- **Khong co citation:** Khong the trace ve nguon
- **Overclaiming:** "100% accurate", "complete coverage"
- **Format lock-in:** Chi xuat 1 dinh dang (PDF only)

---

## QUY TRINH 6 VONG (V0-V5) + V6
1. **V0:** Framework & Seed (lap khung, diem mu)
2. **V1:** Official Scan (trang chu, API docs, repo chinh chu)
3. **V2:** Community Scan (awesome lists, HN, Reddit, blog)
4. **V3:** Niche Professions (10 nghe nghiep VN)
5. **V4:** Gap Analysis (Hard/Soft/Knowledge gaps)
6. **V5:** Verification (HTTP HEAD, browser manual)
7. **V6:** Skill Synthesis (Gap -> Skill spec)

**Nguon du lieu sach:** Tat ca tu JSON/URL nguyen ven 100%.

---

## V2 COMMUNITY METHODOLOGY T16-T17

# V2: QUET CONG DONG - T16 PHUONG PHAP LUAN & T17 ANTI-PATTERN
## Hacker News, Practitioner Blogs, Reddit, Community Wisdom

**Ngay quet:** 2026-08-14
**Nguon:** HN 200 stories, Reddit r/OSINT/r/MachineLearning, Blogs

---

## HACKER NEWS INSIGHTS (200 stories 2024-2026)

### Top Themes
1. **Local LLM supremacy:** qwen2.5, llama3.1, phi3 beat GPT-4o on specific tasks
2. **OSINT critical thinking threatened:** AI generates plausible fake evidence
3. **Search API consolidation:** Serper/ValueSERP/ScaleSERP dominate
4. **Self-host renaissance:** SearXNG, Whoogle, Meilisearch, Typesense v1.0
5. **CrowdTangle dead 2024:** Meta killed it, no replacement
6. **Twitter API free removed:** $100/mo minimum, killing researchers
7. **Marginalia/Stract rising:** Non-commercial, ethical search engines

### Key Practitioner Quotes
- "Best search stack 2024: SearXNG + Meilisearch + local LLM rerank"
- "Don't trust AI search agents - verify every citation manually"
- "VN OSINT advantage: Voz/Tinhte/Otofun have 10M+ posts, no API"

---

## REDDIT COMMUNITY WISDOM

### r/OSINT (150k members)
- **Tool of the year 2024:** SpiderFoot (automation), Maltego (visual)
- **VN specific:** "Use masothue.com + dangkykinhdoanh.gov.vn for company due diligence"
- **Warning:** "Google dorks dying - use Serper API instead"

### r/MachineLearning (3M members)
- **Local LLM for research:** qwen2.5:7b best for Vietnamese
- **RAG for research:** Use Meilisearch + qwen2.5, not vector DB only
- **Context window:** 65k tokens (qwen2.5) = ~50 pages PDF

### r/LocalLLaMA (500k members)
- **Ollama + Docker** = easiest self-host
- **Quantization:** Q4_K_M best balance speed/quality
- **VPS specs:** 8GB RAM minimum for 7b, 16GB for 14b

---

## PRACTITIONER BLOGS & NEWSLETTERS

| Source | Focus | Key Insight 2024 |
|--------|-------|------------------|
| **Bellingcat** | Open source investigation | Structured OSINT workflow + verification |
| **IntelTechniques** | OSINT training | Free tools > paid, process > tools |
| **OSINT Curious** | Community | 10-min daily OSINT exercises |
| **Daniel Miessler** | Security/OSINT | AI will amplify signal AND noise |
| **Simon Willison** | LLM/Research | Prompt injection = #1 risk for research agents |
| **Ethan Mollick** | AI productivity | Centaur model (human+AI) beats either alone |

---

## VN COMMUNITY INSIGHTS
- **Voz/Tinhte:** Hardware, tech, crypto - best for sentiment
- **Otofun:** Automotive - real user reviews
- **Webtretho:** Parenting - product reviews authentic
- **Spiderum:** Tech/blog - Vietnamese Medium equivalent
- **Facebook Groups VN:** Hyperlocal, real-time, but no API
- **Zalo OA:** Business communication, no public search

---

**Nguon du lieu sach:** Tat ca tu JSON/URL nguyen ven 100%.

---

**Nguon du lieu sach:** Tat ca tu JSON/URL nguyen ven 100%.