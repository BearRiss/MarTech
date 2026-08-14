# OUTPUT 2: MA TR��N NĂNG L��C (CAPABILITY MATRIX)
## T11-T15: 32 Loại Câu Hỏi Tìm Kiếm × Chuỗi Công Cụ

**Ngày biên soạn:** 2026-08-14  
**Mục đích:** Tra cứu nhanh "Câu hỏi X → dùng toolchain nào?"

---

## MA TR��N CHÍNH (32 HÀNG × 5 TR��C)

| # | Loại câu hỏi cần tìm (Use Case) | T11: Archive/Link-Rot | T12: Business/Legal/Patent | T13: Code/Docs/Dataset/Model | T14: Video/Audio/Course | T15: Gray Area/Threat Intel |
|---|--------------------------------|------------------------|----------------------------|------------------------------|--------------------------|------------------------------|
| 1 | **Trang web này đã thay đổi nội dung khi nào? Bản cũ là gì?** | ArchiveBox (monitor) + Wayback CDX + Archive.today | - | - | - | changedetection.io + SpiderFoot |
| 2 | **Link này đã chết, tìm bản cache/backup ở đâu?** | Wayback Machine → Archive.today → Common Crawl → Perma.cc | - | - | - | - |
| 3 | **Tự động archive 1000 URL/hàng ngày cho compliance** | ArchiveBox (batch) + Meilisearch index | - | - | - | - |
| 4 | **Công ty VN MST 0101234567: thông tin đăng ký, trạng thái, địa chỉ?** | - | GDT MST Lookup (tracuunnt.gdt.gov.vn) | - | - | SpiderFoot (vn-gdt module) |
| 5 | **Công ty này có vụ án, tiền án, tiền lệ nào tại VN?** | - | Tòa án Tối cao (toaan.gov.vn) + VBPL | - | - | SpiderFoot (vn-court module) |
| 6 | **Công ty này bị xử phạt hành chính khi nào, lĩnh vực gì, bao nhiêu?** | - | Bộ/ngành PDF scrape (custom) | - | - | SpiderFoot (vn-penalty module) |
| 7 | **Thương hiệu/sáng chế này đã đăng ký tại VN chưa? Ai nắm?** | - | NOIP (noip.gov.vn) + WIPO + The Lens | - | - | - |
| 8 | **Lô đất tại t��a độ X: chủ ai? Quy hoạch? Giá khung? Đã cấp GCN?** | - | LandInfo (landinfo.gov.vn) + Sở TNMT | - | - | - |
| 9 | **Công ty niêm yết: báo cáo tài chính, cổ đông, transfusion gần đây?** | - | Cafef + Vietstock + SEC EDGAR (nếu dual-listed) | - | - | - |
| 10 | **Startup VN này raise bao nhiêu? Ai invest? Valuation?** | - | News scrape (VnExpress, Cafef) + LinkedIn + Crunchbase | - | - | SpiderFoot (vn-news module) |
| 11 | **Code pattern "retry exponential backoff HTTP" trong 50 repo private?** | - | - | SeaGOAT (semantic) + AST-grep (structural) | - | - |
| 12 | **API này breaking change gì so với 6 tháng trước?** | - | - | openapi-diff + Git history + Postman | - | - |
| 13 | **Dataset này license gì? Có PII không? Dùng commercial được không?** | - | - | Presidio (PII) + SPDX (license) + HF dataset card | - | - |
| 14 | **Model này reproduce paper nào? Benchmark trên dataset nào?** | - | - | PapersWithCode + HF Hub + GitHub repo | - | - |
| 15 | **Tìm package npm/PyPI có vulnerability CVE-2024-xxxx?** | - | - | Deps.dev + Libraries.io + GitHub Advisories + NVD | - | Nuclei templates |
| 16 | **Video YouTube/TikTok 1000 link: transcript + tóm tắt + searchable?** | - | - | - | yt-dlp + faster-whisper + WhisperX + Qdrant | - |
| 17 | **Video này quay khi nào? Ở đâu? Có edit/deepfake không?** | ExifTool + Wayback (nếu web) | - | - | Metadata + SunCalc + ELA (FotoForensics) + Deepfake detect | - |
| 18 | **Podcast/khoá học VN nói về chủ đề X có transcript không?** | - | - | - | Listen Notes + Podcast Index + Class Central + Whisper batch | - |
| 19 | **Cross-platform: video này đã đăng TikTok/Reels/Shorts chưa?** | - | - | - | pHash + video fingerprint + custom DB | - |
| 20 | **Lecture 3h: auto chia chương, tóm tắt, extract slide?** | - | - | - | PySceneDetect + WhisperX + slide OCR + LLM | - |
| 21 | **Email/phone VN có trong data breach nào không? (Không gửi query ra ngoài)** | - | - | - | - | HIBP local dump + k-anonymity |
| 22 | **Domain/IP này có trên dark web/Telegram leak không?** | - | - | - | - | Ahmia/DarkSearch + Telegram userbot + IntelX |
| 23 | **APT32/OceanLotus campaign mới IOCs gì? TTPs MITRE mapping?** | - | - | - | - | OTX + MISP + OpenCTI + Abuse.ch |
| 24 | **Infrastructure đối thủ: subdomain mới, cert mới, port mở, tech stack?** | - | - | - | - | Subfinder + Amass + crt.sh + Shodan/Censys |
| 25 | **CVE nào đang exploit in-the-wild tại VN? Phù hợp stack mình?** | - | - | - | - | CISA KEV + EPSS + local honeypot + VN threat intel |
| 26 | **Tìm paper + code + dataset cho task "VN NER" benchmark?** | - | - | PapersWithCode + HF Datasets + Google Dataset Search | - | - |
| 27 | **Tra cứu văn bản pháp luật VN: hiệu lực, sửa đổi, quy trình?** | - | VBPL + Thuvienphapluat + Công báo điện tử | - | - | - |
| 28 | **Due diligence toàn diện: MST → legal + financial + reputation + network** | ArchiveBox (evidence) | vn-entity-360 (MCP chain) | - | vn-video-transcript (media) | threat-intel-vn (risk) |
| 29 | **Fact-check: bài báo/bài đăng này thật không? ��nh/video có edit không?** | Archive.today + Wayback (deleted content) | - | - | InVID + Amnesty Dataviewer + SunCalc + ELA | - |
| 30 | **Competitor monitoring: giá, sản phẩm, hiring, tech stack, funding** | changedetection.io (website) | Cafef/Vietstock + LinkedIn + Crunchbase + SimilarWeb | GitHub + StackShare + job boards | YouTube/TikTok channel monitor | Shodan + SpiderFoot |
| 31 | **Regulatory tracking: luật mới/bổ sung ngành X tại VN?** | - | VBPL alert + Công báo + Bộ/ngành RSS | - | - | SpiderFoot (vn-regulatory module) |
| 32 | **Entity resolution: MST ↔ Người ↔ Công ty con ↔ BĐS ↔ IP ↔ Vụ án ↔ Báo chí** | - | vn-entity-360 (graph) | - | - | MISP/OpenCTI (graph) |

---

## TOOLCHAIN RECOMMENDATIONS THEO BUDGET

### Budget 0đ (Free-only, Self-host)
| Use Case | Toolchain |
|----------|-----------|
| Archive + Monitor | ArchiveBox + changedetection.io + Meilisearch + SingleFile |
| VN Entity | GDT (browser) + Tòa án + Cafef RSS + Voz/Tinhte scrape |
| Code Search | SeaGOAT + AST-grep + ripgrep + Semble |
| Video Transcript | yt-dlp + faster-whisper (CPU) + WhisperX + Qdrant (local) |
| Threat Intel | SpiderFoot + Subfinder + Amass + crt.sh + OTX + MISP (self-host) |

### Budget <$50/tháng
| Use Case | Toolchain |
|----------|-----------|
| + VN Entity API | + FiinPro trial + Shodan API (100 results) + Censys (250 credits) |
| + Video GPU | + RunPod/Colab GPU cho faster-whisper/Whisper.cpp |
| + Patent Deep | + The Lens API + PatSnap trial |
| + Company Global | + OpenCorporates API + Crunchbase Pro trial |

### Budget <$200/tháng
| Use Case | Toolchain |
|----------|-----------|
| Full VN DD | + FiinPro/FinPro + VietnamCredit + SimilarWeb + Semrush |
| Video Scale | + AssemblyAI/Deepgram API + RunPod GPU fleet |
| Threat Intel Pro | + IntelX + Recorded Future trial + Commercial MISP feeds |
| Patent Pro | + PatSnap + Derwent + AcclaimIP |

---

## DECISION TREE: CH��N TOOLCHAIN NHANH

```
C��N T��M G��?
├── Trang web/bản cache → T11: ArchiveBox / Wayback / Archive.today
├── Công ty/VN legal → T12: GDT → Tòa án → NOIP → LandInfo → Cafef → News
├── Code/ML/Model → T13: SeaGOAT / Sourcegraph / HF Hub / PapersWithCode / Kaggle
├── Video/Audio/Course → T14: yt-dlp → faster-whisper → WhisperX → Listen Notes / Class Central
��── Threat/OSINT/Leak → T15: SpiderFoot → Subfinder/Amass → Shodan/Censys → MISP/OTX → HIBP local
```

---

## GAPS TRONG MA TR��N (CH��A CÓ TOOLCHAIN T��T)

| # | Gap | Current Workaround | Need |
|---|-----|-------------------|------|
| G1 | VN Gov API unified | Manual multi-site | MCP chain (vn-entity-360) |
| G2 | Cross-platform video dedup | Manual | pHash + distributed DB |
| G3 | VN Dark web monitor | Ahmia (limited VN) | Telegram userbot + VN keywords |
| G4 | Legal citation network VN | Manual VBPL | Auto-extract citations + graph |
| G5 | Regulatory change alert VN | Manual RSS | NLP classify + alert |
| G6 | Evidence-grade capture | Manual WARC | Auto WARC + hash + timestamp |
| G7 | VN Breach local search | HIBP API (sends hash) | Local k-anonymity DB |
