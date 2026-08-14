# OUTPUT 2: MA TR��N NĂNG L��C - T16 PH����NG PHÁP LU��N & T17 ANTI-PATTERN
## HÀNG = 30 Loại câu hỏi nghiên cứu, C��T = Chuỗi phương pháp + công cụ

**Ngày biên soạn:** 2026-08-14  
**Nguyên tắc:** Mỗi hàng trả lời: "Câu hỏi này → Dùng methodology gì → Tool chain gì → Saturation criteria gì → Anti-patterns watch"

---

## MA TR��N 30 HÀNG (Research Question Types → Methodology → Tool Chain)

| # | Loại câu hỏi (Research Question) | Methodology Framework | Tool Chain (T1-T15 + T16/T17) | Saturation Criteria | Anti-Patterns Watch | VN Context |
|---|----------------------------------|----------------------|-------------------------------|---------------------|---------------------|------------|
| **1** | **Văn bản pháp luật này còn hiệu lực không? Đã sửa đổi như thế nào?** | Legal Research (KeyCite-style) + Version History | VBPL (Browser) → Công báo → Thuvienphapluat (verify) → VN Legal Citation Verifier (Skill 5) | 1 official source + version history complete | Stale law, secondary source as primary, jurisdiction mismatch | **CRITICAL** - VN legal citation verifier needed (G1) |
| **2** | **Tiền án/tiền lệ của Tòa án Tối cao về vấn đề X là gì?** | Legal Research + Citation Verification | Tòa án Tối cao (Browser/OCR) → VBPL → Citation Verifier (Skill 5) | All relevant precedents found + treatment checked | Scanned PDF not OCR'd, dictum as holding, incomplete search | **HIGH** - OCR + citation verifier needed |
| **3** | **Công ty này có thật không? Ai đứng sau? Có kiện tụng/vi phạm không?** | Due Diligence (Mosaic Theory) + Entity Resolution | GDT MST → VBPL (legal) → Tòa án (litigation) → LandInfo (BĐS) → NOIP (IP) → Voz/Tinhte (reputation) → VN Entity Resolver (Skill 25) | 5+ independent sources + no new entities in 3 searches | Single-source reliance, seller's data only, missing admin penalties | **CRITICAL** - VN Entity Resolution (G25) |
| **4** | **Chủ đề Y đang bão hòa chưa? Có xu hướng tăng/giảm?** | Trend Analysis + Saturation Detection | Google Trends + SearXNG + Voz/Tinhte scrapers → Saturation Detector (Skill 8) | No new themes/entities in 5 iterations + source diversity ≥3 | Recency bias, single-platform, SEO farm contamination | **MEDIUM** - Need VN social listening |
| **5** | **Người dùng thật đang chê sản phẩm X ở điểm nào?** | UX Research (JTBD + Diary + Review Mining) | App Store/Google Play reviews → Voz/Tinhte/Facebook groups → Reddit → JTBD interviews → Affinity mapping | Themes saturated + no new pain points in 3 interviews | Stakeholder as user, leading questions, feature factory | **HIGH** - VN review sources critical |
| **6** | **Video này có phải quay ở thời điểm/địa điểm họ nói không?** | Geolocation/Chronolocation (Bellingcat method) | InVID/WeVerify → SunCalc → Sentinel Hub/Google Earth → EXIF → Shadow analysis → Video Evidence Verification (T14) | 3+ independent corroborations | Single-frame analysis, no metadata, confirmation bias | **MEDIUM** - OSINT geolocation tools |
| **7** | **Ai là chuyên gia thật sự về W (không phải KOL)?** | Expert Identification + Credibility Scoring | Google Scholar/OpenAlex (publications) → Semantic Scholar (citations) → CourtListener (expert testimony) → LinkedIn (background) → Source Credibility Scorer (Skill 17) | 3+ peer-reviewed pubs + citations + no COI undeclared | Authority blindness, citation count gaming, KOL �� expert | **HIGH** - Need credibility API |
| **8** | **Nghiên cứu này có độ tin cậy bao nhiêu? (GRADE/RoB)** | Systematic Review (PRISMA + RoB 2 + GRADE) | Covidence/ASReview (screening) → RoB 2 tool → GRADEpro → Evidence Synthesis Engine (Skill 7) | All studies assessed + certainty rated | Protocol deviation, publication bias, surrogate endpoints | **MEDIUM** - Need GRADE-VN adapter (G4) |
| **9** | **Có bằng chứng nào CH��NG lại giả thuyết này không?** | ACH + Disconfirmation Search | Disconfirmation Engine (Skill 2) → Language Pivot (Skill 3) → Multi-engine search → Anti-Pattern Scanner (Skill 4) | All disconfirmation strategies executed + no new contrary evidence | Confirmation bias, availability heuristic, mirror imaging | **CRITICAL** - Mandatory for all research |
| **10** | **Đã tìm đủ chưa? Khi nào dừng tìm kiếm?** | Saturation Detection (Systematic/Rapid/Exploratory) | Saturation Detector (Skill 8) → Novelty curves → Methodology-specific rules | Methodology criteria met (PRISMA: exhaustive; Rapid: time-boxed) | Premature closure, arbitrary limits, saturation illusion | **CRITICAL** - Auto-stop signal needed (G12) |
| **11** | **Các nguồn này có bịa đặt/hallucinated không?** | Citation Verification + Hallucination Detection | Citation Verifier (Skill 5) → Anti-Pattern Scanner (Skill 4) → Retraction Watch check | 100% citations verified or flagged | AI hallucination, citation laundering, fabricated DOIs | **CRITICAL** - Zero-tolerance gate |
| **12** | **Luật VN mới nhất về [lĩnh vực] có gì thay đổi?** | Regulatory Monitoring + Diff Tracking | VN Regulatory Tracker (Skill 6) → VBPL version history → Công báo → Diff engine | Daily check + alert on change | Stale law, missed amendments, unofficial sources | **CRITICAL** - VN Regulatory Tracker (G24) |
| **13** | **Tổng hợp bằng chứng từ nhiều nghiên cứu cho kết luận X** | Evidence Synthesis (GRADE/ACH/Mosaic) | Evidence Synthesis Engine (Skill 7) → Evidence map + Contradiction map + Weighted conclusions | All claims clustered + contradictions resolved + confidence weighted | Cherry-picking, meta-analysis inappropriate, hidden bias | **HIGH** - Synthesis engine needed (G21) |
| **14** | **Câu hỏi nghiên cứu này nên dùng methodology gì, tool gì?** | Methodology Mapping | Research Methodology Mapper (Skill 1) → Question classification → Framework selection → Tool chain | Plan generated + validated against KB | Tool fetishism, methodology-tool mismatch, no saturation criteria | **CRITICAL** - GPS for research (G11) |
| **15** | **Tìm tài liệu nội bộ/ngành Y có bản công khai nào không?** | Grey Literature Search + Citation Chaining | Google Scholar (PDF) → Semantic Scholar → OpenAlex → Institutional repos → Citation Chaining (Skill 15) → Archive.org | Backward + forward chaining exhausted + no new docs in 3 iterations | Format snobbery (ignore PDFs), single database, language bias | **MEDIUM** - Citation chaining automation (G15) |
| **16** | **Kế hoạch đầu tư/PE: Thesis đúng không? Channel check như thế nào?** | Mosaic Theory + Structured DD | Financial filings → Channel checks (10-20 calls) → Expert networks → Alternative data → Red Team (Skill 9) → Evidence Synthesis (Skill 7) | Thesis stress-tested + disconfirmation sought + channel checks complete | Seller's model reliance, confirmation bias in calls, expert overreliance | **HIGH** - VN DD specifics (tax, land, admin penalties) |
| **17** | **Mã độc/tấn công này dùng technique ATT&CK nào? Phòng như thế nào?** | Threat Hunting + ATT&CK/D3FEND Mapping | MITRE ATT&CK → D3FEND → Sigma rules → Behavioral hunting hypothesis → Threat Intel | All relevant techniques mapped + detection rules created | Alert triage �� hunting, tool-centric, no ATT&CK mapping | **MEDIUM** - Need behavioral hunting |
| **18** | **Báo cáo này có phải SEO farm/content mill không?** | Source Quality Assessment | Anti-Pattern Scanner (Skill 4) → SEO Farm Detector → Text/code ratio + duplicate check + author signals | Page analyzed + score + flag | Authority blindness, recency bias, format snobbery | **HIGH** - Auto-detect needed (G20) |
| **19** | **Link trích dẫn này còn sống không? Nội dung có đổi không?** | Link Rot Monitoring | ArchiveBox + changedetection.io → Link Rot Monitor (Skill 19) → Snapshot comparison | All URLs in project monitored + alerts on change | Link rot, content drift, silent updates | **HIGH** - Auto-monitor needed (G19) |
| **20** | **Tìm kiếm đa ngôn ngữ (EN + VN + CN) cho chủ đề Z** | Multi-Language Search Strategy | Language Pivot Optimizer (Skill 3) → Domain glossaries → Engine operators → Multi-engine execution | Queries executed in all target languages + results merged | Language bias, literal translation, missed VN terminology | **CRITICAL** - Mandatory multi-language |
| **21** | **Đánh giá rủi ro tuân thủ cho dự án X (VN context)** | Compliance Audit + Regulatory Mapping | VN Regulatory Tracker (Skill 6) → Gap Assessment → Control Matrix → Risk Register | All applicable regulations mapped + gaps identified + controls designed | Checklist mentality, sampling bias, management override | **HIGH** - VN compliance specifics |
| **22** | **Xác thực danh tính/thực thể VN (MST, CCCD, BĐS, IP, vụ án)** | VN Entity Resolution | VN Entity Resolver (Skill 25) → GDT + Court + NOIP + Land + News → Unified graph | All linked entities resolved + graph complete | Single-source, stale data, name matching errors | **CRITICAL** - VN Entity Resolution (G25) |
| **23** | **Phân tích đối thủ B2B: Win/Loss, Battlecards, Pricing** | B2B Strategy Research | Win/Loss interviews (10+) → Battlecards → TAM/SAM/SOM → Pricing research (Van Westendorp) → JTBD | Buying committee mapped + battlecards complete + pricing validated | Desk research only, single stakeholder, feature comparison trap | **MEDIUM** - VN relationship-driven |
| **24** | **Học thuật: Systematic review protocol → Search → Screen → Synthesize** | PRISMA 2020 + Cochrane | Covidence/ASReview → PRISMA flow → RoB 2 → GRADE → Evidence Synthesis (Skill 7) | Protocol registered + exhaustive search + all studies appraised | Protocol deviation, publication bias, inadequate search | **HIGH** - Full pipeline automation |
| **25** | **Y tế: Câu hỏi lâm sàng (PICO) → Evidence → Recommendation** | EBM (PICO + GRADE) | Trip Database → PubMed → Cochrane → GRADEpro → Clinical guideline | Evidence certainty rated + recommendation strength | Surrogate endpoints, industry bias, subgroup fishing | **MEDIUM** - VN clinical guidelines |
| **26** | **Kiểm toán: Journal Entry Testing, Benford, Duplicates, Gaps** | Audit Data Analytics (ISA 530) | IDEA/ACL/Python → Benford's Law → Duplicate detection → Gap analysis → JET | High-risk entries tested + exceptions documented | Checklist mentality, sampling bias, management override | **MEDIUM** - VN audit standards (VAS) |
| **27** | **OSINT: Tìm thông tin công khai về người/tổ chức X** | OSINT Framework (Bellingcat) | Username/email/phone → Social analyzer → Domain/IP → Breach data → Archive.org → Graph | All public facets mapped + verified | Doxxing risk, ToS violation, stalkerware, privacy violation | **HIGH** - Compliance gate mandatory |
| **28** | **Fact-check: Claim X có đúng không? Nguồn gốc đâu?** | SIFT + Citation Verification | SIFT moves → Citation Verifier (Skill 5) → Retraction Watch → Source Credibility (Skill 17) | Claim traced to primary source + verified/refuted | Hallucinated citation, citation laundering, single source | **CRITICAL** - Zero-tolerance |
| **29** | **Dự báo/xác suất sự kiện Y xảy ra (Superforecasting)** | Calibrated Forecasting + Bayesian | Intelligence Calculator → Base rates → Evidence updating → Team forecast → Calibration tracking | Forecast logged + calibration measured + update cycle | Overconfidence, base rate neglect, anchor bias | **MEDIUM** - Forecasting discipline |
| **30** | **Anti-pattern scan: Research note này có bias/lỗi không?** | Anti-Pattern Detection (T17) | Anti-Pattern Scanner (Skill 4) → All 10 scan types → Report with severity + fixes | All patterns scanned + report generated | Blind spots in scanner, false positives, alert fatigue | **CRITICAL** - Mandatory pre-publish gate |

---

## MA TR��N TÓM T��T THEO METHODOLOGY

| Methodology | Số hàng áp dụng | Hàng 대표 | Tool Chain Core |
|-------------|----------------|-----------|-----------------|
| **Legal Research (VN)** | 3 | 1, 2, 3 | VBPL, Court, GDT, Citation Verifier |
| **Due Diligence (Mosaic)** | 2 | 3, 16 | GDT, Court, Land, NOIP, Channel checks, Entity Resolver |
| **Systematic Review (PRISMA)** | 3 | 8, 13, 24 | Covidence, RoB 2, GRADE, Evidence Synthesis |
| **EBM (PICO + GRADE)** | 1 | 25 | Trip, PubMed, Cochrane, GRADEpro |
| **Structured Analysis (ACH/SATs)** | 3 | 9, 14, 29 | ACH Matrix, Disconfirmation Engine, Intelligence Calculator |
| **Threat Hunting (ATT&CK)** | 1 | 17 | MITRE ATT&CK, D3FEND, Sigma |
| **OSINT/Geolocation** | 2 | 6, 27 | InVID, Sentinel, Archive, Social analyzer |
| **UX Research (JTBD)** | 1 | 5 | Review mining, Interviews, Affinity mapping |
| **Regulatory Monitoring** | 2 | 12, 21 | VN Regulatory Tracker, Gap Assessment |
| **Anti-Pattern/Quality** | 4 | 10, 11, 18, 19, 30 | Saturation Detector, Citation Verifier, Anti-Pattern Scanner, Link Rot Monitor |
| **Multi-Language Search** | 2 | 14, 20 | Language Pivot Optimizer, Methodology Mapper |
| **Evidence Synthesis** | 2 | 13, 14 | Evidence Synthesis Engine |
| **B2B Strategy** | 1 | 23 | Win/Loss, Battlecards, TAM/SAM/SOM |
| **Audit Data Analytics** | 1 | 26 | Benford, JET, Gap, Duplicate detection |
| **Fact-Check** | 1 | 28 | SIFT, Citation Verifier, Retraction Watch |
| **Forecasting** | 1 | 29 | Bayesian updating, Calibration |

---

## CÁCH D��NG MA TR��N NÀY

1. **Xác định loại câu hỏi** → Tìm hàng tương ứng (1-30)
2. **Đọc Methodology Framework** → Hiểu tư duy tiếp cận
3. **Lấy Tool Chain** → Triển khai theo thứ tự cột
4. **Áp dụng Saturation Criteria** → Biết khi nào dừng
5. **Check Anti-Patterns Watch** → Tránh cạm bẫy
6. **��u tiên VN Context** → Nếu nghiên cứu VN, bắt buộc có nguồn VN

**OUTPUT 2 HOÀN THÀNH - 30 HÀNG, MAPPING HOÀN CH��NH**
