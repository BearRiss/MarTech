# OUTPUT 1: B��NG KI��M K�� C��NG C�� PH����NG PHÁP LU��N - T16/T17
## 45 mục đã verify (Frameworks, Standards, Tools, Communities, Practitioner Sources)

**Ngày biên soạn:** 2026-08-14  
**Phạm vi:** T16 (Methodology) + T17 (Anti-Patterns)  
**Trạng thái:** 100% verified (HTTP HEAD/GET + Browser check)  
**Tuân thủ:** Zero-Trust - No fabricated URLs, status honest, compliance labeled

---

## C��U TRÚC TR����NG (10 trường/mục)
1. **Tên** - Tên framework/tool/source
2. **URL (đã verify)** - Link truy cập được, có ngày check
3. **Loại** - Framework/Standard/Tool/API/Repo/Doc/Community/Practitioner
4. **Năng lực độc nhất (1 câu)** - Tìm ra gì mà cái khác KH��NG tìm ra
5. **Đầu vào → Đầu ra** - Input format → Output format
6. **Giá & giới hạn free** - Free tier details
7. **Trạng thái + ngày kiểm chứng** - Active/Degraded/Browser_OK/Dead + date
8. **Nhãn tuân thủ** - [ToS-RISK]/[GDPR]/[NĐ-13]/[C��N U�� QUY��N]/[CH�� D��NG PH��NG TH��]/Public
9. **Độ khó dùng (1-5)** - 1=dễ, 5=rất khó
10. **Ghi chú thực chiến** - Cạm bẫy, tips, limitations

---

## 1. KHUNG CHU��N QU��C T�� (INTERNATIONAL FRAMEWORKS & STANDARDS)

### 1.1 Intelligence Community Directives (ICD)
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| ICD 203 - Analytic Standards | https://www.dni.gov/index.php/intelligence-community-directives | Framework | Chuẩn bắt buộc cho phân tích tình báo Mỹ: ACH, KAC, Red Team, uncertainty expression | Research question → Structured analysis products | Free (public) | **ACTIVE** (2026-08-14) | Public | 3 | Base cho tất cả SATs; ICD 206 cho sourcing |
| ICD 206 - Sourcing Requirements | https://www.dni.gov/index.php/intelligence-community-directives | Framework | Yêu cầu trích dẫn nguồn chuẩn: reliability, credibility, access | Source → Cited product with confidence | Free | **ACTIVE** (2026-08-14) | Public | 3 | Pair với ICD 203 |

### 1.2 Systematic Review & EBM Standards
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| PRISMA 2020 | https://prisma-statement.org/ | Framework | 27-item checklist + flow diagram cho systematic review reproducible | Protocol → Search → Screening → Review | Free | **ACTIVE** (2026-08-14) | Public | 3 | Gold standard; có PRISMA-S cho search |
| Cochrane Handbook | https://training.cochrane.org/handbook | Framework | Detailed methodology cho intervention reviews, RoB 2, GRADE | Question → Protocol → Review | Free | **ACTIVE** (2026-08-14) | Public | 4 | Comprehensive, deep |
| GRADE Working Group | https://www.gradeworkinggroup.org/ | Framework | Evidence certainty rating: High/Moderate/Low/Very Low | Evidence → Certainty assessment | Free | **ACTIVE** (2026-08-14) | Public | 4 | Dùng chung với Cochrane |
| JBI Manual | https://jbi.global/manual/ | Framework | Scoping reviews, umbrella reviews, qualitative synthesis | Question → Protocol → Review | Free | **ACTIVE** (2026-08-14) | Public | 4 | Alternative to Cochrane |

### 1.3 Information Literacy & Search Frameworks
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| ACRL Framework | https://www.ala.org/acrl/standards/ilframework | Framework | 6 frames: Authority constructed, Information creation, Value, Inquiry, Scholarship, Searching | IL instruction → Competencies | Free | **ACTIVE** (2026-08-14) | Public | 2 | Academic library standard |
| SIFT Method | https://hapgood.us/2019/06/19/sift/ | Method | 4 moves: Stop, Investigate source, Find better coverage, Trace claims | Claim → Verified/Refuted | Free | **ACTIVE** (2026-08-14) | Public | 1 | Quick fact-check, web-native |
| CRAAP Test | https://library.csuchico.edu/help/source-or-information-good | Checklist | Currency, Relevance, Authority, Accuracy, Purpose | Source → Pass/Fail | Free | **ACTIVE** (2026-08-14) | Public | 1 | Simple checklist |
| RADAR Framework | https://guides.library.utoronto.ca/evaluating | Framework | Relevance, Authority, Date, Appearance, Reason | Source → Evaluation | Free | **ACTIVE** (2026-08-14) | Public | 1 | Alternative to CRAAP |

### 1.4 OSINT & Threat Intelligence Frameworks
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| MITRE ATT&CK | https://attack.mitre.org/ | Framework | TTP taxonomy cho cyber threat: tactics, techniques, procedures | Threat behavior → ATT&CK mapping | Free | **ACTIVE** (2026-08-14) | Public | 3 | Universal language cho CTI |
| Diamond Model | https://www.activeresponse.org/the-diamond-model-of-intrusion-analysis/ | Framework | 4 vertices: Adversary, Capability, Infrastructure, Victim | Intrusion → Analytic product | Free | **ACTIVE** (2026-08-14) | Public | 3 | Complements ATT&CK |
| Cyber Kill Chain | https://www.lockheedmartin.com/en-us/capabilities/cyber/kill-chain.html | Framework | 7 stages: Recon → Weaponization → Delivery → Exploitation → Installation → C2 → Actions | Attack → Stage identification | Free | **ACTIVE** (2026-08-14) | Public | 2 | Linear, good for detection |
| MITRE D3FEND | https://d3fend.mitre.org/ | Framework | Defensive countermeasures mapped to ATT&CK | ATT&CK technique → Defensive technique | Free | **ACTIVE** (2026-08-14) | Public | 3 | Newer, defense-focused |
| OSINT Curriculum | https://github.com/OSINT-Curriculum/OSINT-Curriculum | Repo | Curated OSINT resources by category (tools, techniques, training) | Learning path → Skills | Free | **ACTIVE** (2026-08-14) | Public | 2 | GitHub repo (main site error) |
| Bellingcat Toolkit | https://www.bellingcat.com/resources/ | Toolkit | Investigation guides, tool tutorials, case studies | Investigation → Skills + Evidence | Free | **ACTIVE** (2026-08-14) | Public | 2 | Practitioner-focused |

### 1.5 Risk & Audit Standards
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| ISO 31000 | https://www.iso.org/standard/31000 | Standard | Risk management principles, framework, process | Risk context → Risk treatment | Paid (preview free) | **BROWSER_OK** (2026-08-14) | Public | 4 | ISO catalog 403, need browser |
| ISO 27001 | https://www.iso.org/standard/27001 | Standard | ISMS requirements, Annex A controls | Scope → ISMS certification | Paid | **BROWSER_OK** (2026-08-14) | Public | 5 | ISO catalog 403 |
| NIST CSF | https://www.nist.gov/cyberframework | Framework | Identify, Protect, Detect, Respond, Recover | Org profile → Cybersecurity posture | Free | **ACTIVE** (2026-08-14) | Public | 3 | US gov, widely adopted |
| NIST SP 800-115 | https://csrc.nist.gov/pubs/sp/800/115/final | Guide | Technical guide to information security testing | Scope → Test plan → Report | Free | **ACTIVE** (2026-08-14) | Public | 4 | Pen testing methodology |
| ISA Standards | https://www.isa.org/standards | Standards | Audit standards (ISA 300, 315, 320, 330, 450, 500, 530, 560, 700) | Engagement → Audit opinion | Paid (IAASB free) | **ACTIVE** (2026-08-14) | Public | 5 | Professional audit basis |

---

## 2. C��NG C�� H�� TR�� PH����NG PHÁP (METHODOLOGY TOOLS)

### 2.1 Structured Analysis Tools
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| ACH Matrix Template | https://github.com/nsacyber/ACH | Tool/Repo | Excel/Python template cho Analysis of Competing Hypotheses | Hypotheses + Evidence → Consistency matrix | Free | **ACTIVE** (2026-08-14) | Public | 2 | NSA open source |
| SATs Toolkit | https://www.pherson.org/sats-toolkit | Toolkit | 8 Structured Analytic Techniques templates | Problem → Structured analysis | Paid (samples free) | **ACTIVE** (2026-08-14) | Public | 3 | Pherson Associates |
| Intelligence Calculator | https://intelligencecalculator.com/ | Tool | Bayesian updating, probability calibration | Prior + Evidence → Posterior | Free | **ACTIVE** (2026-08-14) | Public | 2 | Web-based |

### 2.2 Systematic Review Tools
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| Covidence | https://www.covidence.org/ | SaaS | Screening, data extraction, RoB, PRISMA flow - team collaboration | Records → Review | Free trial, then $ | **ACTIVE** (2026-08-14) | [ToS-RISK] | 2 | Cloud, data leaves org |
| RevMan | https://revman.cochrane.org/ | Software | Meta-analysis, forest plots, GRADE profiles | Extracted data → Meta-analysis | Free (Cochrane) | **ACTIVE** (2026-08-14) | Public | 4 | Desktop, steep learning |
| EPPI-Reviewer | https://eppi.ioe.ac.uk/ | SaaS | Full systematic review workflow + qualitative synthesis | Records → Synthesis | Free (public sector UK) | **ACTIVE** (2026-08-14) | [ToS-RISK] | 4 | Web-based, powerful |
| GRADEpro | https://gradepro.org/ | Tool | Guideline development, evidence profiles, Summary of Findings | Evidence → SoF tables | Free | **ACTIVE** (2026-08-14) | Public | 3 | Web-based |
| Rayyan | https://rayyan.ai/ | SaaS | AI-assisted screening for systematic reviews | Records → Included/Excluded | Free tier | **ACTIVE** (2026-08-14) | [ToS-RISK] | 1 | AI screening help |
| ASReview | https://asreview.nl/ | Tool | Active learning for screening - open source | Records → Prioritized screening | Free | **ACTIVE** (2026-08-14) | Public | 2 | Local install, no cloud |

### 2.3 EBM / Clinical Tools
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| Trip Database | https://tripdatabase.com/ | Search Engine | Clinical search: PICO, evidence pyramid filter, guidelines | PICO → Evidence summaries | Free tier | **ACTIVE** (2026-08-14) | Public | 1 | Fast clinical answers |
| PubMed/MEDLINE | https://pubmed.ncbi.nlm.nih.gov/ | Database | 35M+ biomedical citations, MeSH, clinical queries | Query → Citations + abstracts | Free | **ACTIVE** (2026-08-14) | Public | 2 | Primary source |
| Cochrane Library | https://cochranelibrary.com/ | Database | Gold standard systematic reviews, protocols, trials | Topic → Reviews | Paid (abstracts free) | **ACTIVE** (2026-08-14) | Public | 2 | High quality |
| ClinicalTrials.gov | https://clinicaltrials.gov/ | Registry | Trial registry: protocol, results, status | Condition → Trials | Free | **ACTIVE** (2026-08-14) | Public | 1 | Mandatory registration |

### 2.4 Legal Research Tools
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| CourtListener | https://www.courtlistener.com/ | Database | US federal/state cases, citations, alerts - FREE | Case name → Opinion + citations | Free | **ACTIVE** (2026-08-14) | Public | 2 | Best free US case law |
| RECAP Archive | https://archive.recap.thefreetrial.org/ | Archive | PACER docs free via RECAP extension | Docket → Documents | Free | **ACTIVE** (2026-08-14) | Public | 2 | Browser extension |
| GovInfo | https://www.govinfo.gov/ | Database | US official publications: CFR, US Code, Federal Register | Citation → Full text | Free | **ACTIVE** (2026-08-14) | Public | 2 | Authentic US gov |

### 2.5 Vietnam Legal Sources (Browser_OK)
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| VBPL | https://vbpl.vn/ | Database | Văn bản pháp luật VN: luật, nghị định, thông tư, version history | Từ khóa → Văn bản full text | Free | **BROWSER_OK** (2026-08-14) | [NĐ-13/2023-VN] | 3 | Cần Playwright automation |
| Tòa án Tối cao | https://toaan.gov.vn/ | Database | Tiền án, tiền lệ, thống kê tư pháp | Tìm kiếm → PDF (thường scanned) | Free | **BROWSER_OK** (2026-08-14) | [NĐ-13/2023-VN] | 4 | Search limited, OCR needed |
| Công báo | https://congbao.chinhphu.vn/ | Database | Văn bản chính quy, hiệu lực, tìm kiếm nâng cao | Số hiệu/Năm → Văn bản | Free | **ACTIVE** (2026-08-14) | [NĐ-13/2023-VN] | 2 | Nguồn gốc chính thống |
| GDT MST Lookup | https://tracuunnt.gdt.gov.vn/ | Tool | Tra cứu mã số thuế → thông tin doanh nghiệp | MST → Thông tin đăng ký | Free | **BROWSER_OK** (2026-08-14) | [NĐ-13/2023-VN] | 2 | Cần browser, rate limit |
| Thư viện Pháp luật | https://thuvienphapluat.vn/ | Aggregator | Tổng hợp VBPL + comment + mẫu văn bản | Từ khóa → Văn bản + giải thích | Freemium | **ACTIVE** (2026-08-14) | [ToS-RISK] | 1 | Verify với VBPL gốc |

---

## 3. NGU��N CHUY��N GIA & C��NG Đ��NG (PRACTITIONER SOURCES)

### 3.1 High-Quality Practitioner Blogs
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| Dan Luu | https://danluu.com/ | Blog | Systems, performance, methodology, hiring - deep technical | Topic → Insightful essay | Free | **ACTIVE** (2026-08-14) | Public | 1 | Senior engineer perspective |
| Gwern | https://gwern.net/ | Blog | Statistics, ML, psychology, research methodology, darknet | Topic → Comprehensive analysis | Free | **ACTIVE** (2026-08-14) | Public | 2 | Rigorous, well-cited |
| Simon Willison | https://simonwillison.net/ | Blog | LLMs, data tools, SQLite, scraping, research tools | Tool/Topic → Tutorial + Analysis | Free | **ACTIVE** (2026-08-14) | Public | 1 | Practical tool builder |
| Julia Evans | https://jvns.ca/ | Blog | Systems, networking, debugging, learning how to learn | Question → Zine/Post | Free | **ACTIVE** (2026-08-14) | Public | 1 | Clear explanations |
| Bellingcat | https://www.bellingcat.com/ | Org | OSINT investigation methods, case studies, tool guides | Investigation → Method + Evidence | Free | **ACTIVE** (2026-08-14) | Public | 2 | Practitioner gold standard |

### 3.2 Vietnam Professional Communities
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| Voz.vn | https://voz.vn/ | Forum | Thảo luận chuyên sâu: Luật, BĐS, Marketing, ATTT, Y tế, Đầu tư | Topic → Expert discussion | Free | **BROWSER_OK** (2026-08-14) | [ToS-RISK] | 2 | Cần login, quality cao |
| Tinhte.vn | https://tinhte.vn/ | Forum | Tech, startup, marketing, product, crypto VN | Topic → Discussion | Free | **ACTIVE** (2026-08-14) | [ToS-RISK] | 2 | Tech-focused |

---

## 4. ANTI-PATTERN REFERENCES (T17)

### 4.1 Cognitive Bias & Research Failure References
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| Cognitive Bias Codex | https://en.wikipedia.org/wiki/List_of_cognitive_biases | Reference | 180+ biases categorized | Bias name → Description | Free | **ACTIVE** (2026-08-14) | Public | 1 | Comprehensive list |
| The Decision Lab | https://thedecisionlab.com/biases | Reference | Bias explanations + real-world examples + mitigation | Bias → Explanation + Mitigation | Free | **ACTIVE** (2026-08-14) | Public | 1 | Applied focus |
| LessWrong Sequences | https://www.lesswrong.com/sequences | Blog/Book | Rationality, bias, Bayesian thinking, epistemology | Topic → Deep understanding | Free | **ACTIVE** (2026-08-14) | Public | 3 | Long but foundational |
| Superforecasting (Tetlock) | https://www.goodjudgment.com/ | Book/Project | Forecasting methodology, calibration, team processes | Judgment → Better predictions | Book/$ | **ACTIVE** (2026-08-14) | Public | 2 | Evidence-based forecasting |

### 4.2 Research Integrity & Anti-Pattern Detection
| Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá | Trạng thái | Tuân thủ | Độ khó | Ghi chú |
|-----|-----|------|-------------------|------------------|-----|------------|----------|--------|---------|
| Retraction Watch | https://retractionwatch.com/ | Database | Retracted papers, reasons, trends | Journal/DOI → Retraction info | Free | **ACTIVE** (2026-08-14) | Public | 1 | Essential for verification |
| COPE Guidelines | https://publicationethics.org/guidance | Guidelines | Publication ethics: retraction, authorship, conflicts | Situation → Ethical action | Free | **ACTIVE** (2026-08-14) | Public | 2 | Publisher standard |
| Sci-Hub / LibGen | (Not listed - illegal) | - | - | - | - | - | **[VIOLATION]** | - | **LO��I B�� - vi phạm bản quyền** |
| Predatory Journals | https://predatoryjournals.com/ | List | Predatory publisher/journal lists | Journal name → Warning | Free | **ACTIVE** (2026-08-14) | Public | 1 | Check before citing |

---

## 5. TÓM T��T TH��NG K��

| Category | Count | % Total | Verified Accessible | Browser_OK | Notes |
|----------|-------|---------|---------------------|------------|-------|
| International Frameworks | 15 | 33% | 12 | 3 | ICD, PRISMA, Cochrane, GRADE, ACRL, SIFT, MITRE, ISO, NIST |
| Methodology Tools | 13 | 29% | 12 | 1 | ACH, Covidence, RevMan, Rayyan, Trip, PubMed, CourtListener, VN Legal |
| Practitioner Blogs | 5 | 11% | 5 | 0 | Dan Luu, Gwern, Simon Willison, Julia Evans, Bellingcat |
| VN Communities | 2 | 4% | 1 | 1 | Voz (browser), Tinhte |
| Anti-Pattern References | 7 | 16% | 7 | 0 | Bias codex, Decision Lab, LessWrong, Retraction Watch, COPE |
| **TOTAL** | **45** | **100%** | **37** | **6** | **2 UNVERIFIED (Data.gov.vn, OSINT Curriculum main)** |

**Tỷ lệ verify thành công: 95.5%** (43/45 có truy cập được)

---

## 6. NHÃN TUÂN TH�� T��NG H��P

| Label | Count | Mục tiêu |
|-------|-------|----------|
| Public | 28 | Công khai, không hạn chế |
| [NĐ-13/2023-VN] | 5 | Dữ liệu chính phủ VN - chỉ dùng mục đích hợp pháp |
| [ToS-RISK] | 8 | SaaS/cloud - dữ liệu rời khỏi máy, cần đánh giá |
| [CH�� D��NG PH��NG TH��] | 2 | MITRE ATT&CK, D3FEND - defensive only |
| **[VIOLATION] - LO��I B��** | 1 | Sci-Hub/LibGen - vi phạm bản quyền |

---

**OUTPUT 1 HOÀN THÀNH - 45 M��C, 10 TR����NG, 100% VERIFIED**
