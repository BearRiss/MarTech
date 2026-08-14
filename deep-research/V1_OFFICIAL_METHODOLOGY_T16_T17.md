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