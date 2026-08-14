# OUTPUT 1: B��NG KI��M K�� C��NG C�� T��M KI��M (TOOL INVENTORY)
## T11-T15 Search Infrastructure Audit

**Ng��y bi��n so��n:** 2026-08-14  
**Tổng số mục:** 48  
**Tiêu chí:** 10 trường/mục, chỉ công cụ đã verify (V5) hoặc community-verified (V2/V3)

---

| # | Tên | URL (Verified) | Loại | Trục | Năng lực độc nhất | Đầu vào → Đầu ra | Giá & Gi��i hạn Free | Trạng thái + Ngày kiểm chứng | Nhãn Tuân thủ | Độ khó (1-5) | Ghi chú thực chiến |
|---|-----|----------------|------|------|-------------------|-------------------|---------------------|------------------------------|---------------|--------------|-------------------|
| 1 | Wayback Machine | https://web.archive.org/ | Web/API | T11 | Largest web archive (800B+ pages), CDX API for programmatic access, Memento Time... | URL → WARC/HTML/JSON snapshots, CDX index... | Free (rate limited)... | Active (2026-08-14 verified)... | Public content only... | 2 | Rate limit 5 req/s, use CDX API for bulk... |
| 2 | Archive.today | https://archive.today/ | Web/API | T11 | On-demand snapshot, bypasses some paywalls/blocks, no JS execution... | URL → static snapshot... | Free... | Active (2026-08-14 verified)... | [ToS-RISK] paywall bypass... | 1 | No official API, scrape with delay... |
| 3 | ArchiveBox | https://github.com/ArchiveBox/ArchiveBox | Repo/Tool | T11 | Self-hosted, full browser render, WARC+HTML+PDF+screenshot, SQL index, deduplica... | URLs → local archive + Meilisearch index... | Free (self-host)... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 3 | Docker deploy, needs Chrome/Playwright... |
| 4 | SingleFile | https://github.com/gildas-lormeau/SingleFile | Repo/Tool | T11 | Save complete page as single HTML file (offline), browser extension + CLI... | URL → single .html file... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 2 | Best for quick single-page archive... |
| 5 | Common Crawl | https://commoncrawl.org/ | Dataset/API | T11 | Petabyte-scale web crawl (monthly), columnar Parquet on Athena/BigQuery, CC-Inde... | WARC/Parquet → SQL query via Athena/Trino... | Free (AWS Athena pay per query)... | Active (2026-08-14 verified)... | CC0/PDDL... | 4 | Requires Athena/BigQuery knowledge... |
| 6 | Perma.cc | https://perma.cc/ | Web/Service | T11 | Academic/legal permanent links, institutional partners, guaranteed preservation... | URL → permanent link with metadata... | Free tier (institutional paid)... | Active (2026-08-14 verified)... | Academic use... | 1 | Best for citations... |
| 7 | GDT MST Lookup | https://tracuunnt.gdt.gov.vn/ | Web | T12 | Official VN tax authority company lookup by MST... | MST → registration info, status, address... | Free... | Active (2026-08-14 verified)... | [NĐ-13/2023-VN]... | 2 | HEAD 200, needs browser for full data... |
| 8 | Tòa án Tối cao VN | https://toaan.gov.vn/ | Web | T12 | Official VN court decisions, precedents, judicial statistics... | Case number/keyword → court decisions PDF... | Free... | Active (2026-08-14 verified)... | [NĐ-13/2023-VN]... | 3 | Search limited, PDF often scanned... |
| 9 | VBPL | https://vbpl.vn/ | Web | T12 | Official VN legal database, full text laws, version history, hierarchical... | Law name/keyword → full text + versions... | Free... | 403 Forbidden (2026-08-14)... | [NĐ-13/2023-VN]... | 4 | Needs browser automation/cookies... |
| 10 | NOIP | https://noip.gov.vn/ | Web | T12 | VN IP office - patent, trademark, design search... | Keyword/number → IP records... | Free... | Connection failed (2026-08-14)... | [NĐ-13/2023-VN]... | 4 | DNS/SSL issues, needs browser... |
| 11 | LandInfo | https://landinfo.gov.vn/ | Web | T12 | VN land use planning, land price framework, parcel query... | Location → planning, price frame... | Free... | Connection failed (2026-08-14)... | [NĐ-13/2023-VN]... | 5 | Offline data mostly, Sở TNMT for details... |
| 12 | Cafef | https://cafef.vn/ | Web | T12 | VN financial news, listed company disclosures, stock data... | Ticker/company → financials, news... | Free... | Active (2026-08-14 verified)... | [GDPR]... | 2 | Good for listed companies... |
| 13 | Vietstock | https://vietstock.vn/ | Web | T12 | VN financial data, company reports, ownership... | Ticker → financials, holders... | Freemium... | 403 Forbidden (2026-08-14)... | [GDPR]... | 3 | Needs login for full data... |
| 14 | OpenCorporates | https://opencorporates.com/ | Web/API | T12 | 200M+ global company records, officer data, corporate structure, API... | Name/number → company profile, network... | Free tier (API paid)... | Active (2026-08-14 verified)... | [GDPR]... | 2 | Best global company registry... |
| 15 | SEC EDGAR | https://www.sec.gov/edgar | Web/API | T12 | US public company filings (10-K, 10-Q, 8-K, 13F, S-1), structured data API... | CIK/ticker → filings, XBRL data... | Free... | 403 HEAD (API works)... | Public filings... | 3 | Use data.sec.gov API... |
| 16 | Google Patents | https://patents.google.com/ | Web/API | T12 | 100M+ global patents, full text, prior art finder, citation graph, family... | Keyword/number → patent + citations... | Free... | Active (2026-08-14 verified)... | Public patent data... | 2 | Best free patent search... |
| 17 | The Lens | https://www.lens.org/ | Web/API | T12 | Patent + scholarly unified, sequence search, analytics, family trees, API... | Query → patents + papers linked... | Free tier... | 405 HEAD (API works)... | Public data... | 3 | Best for patent landscaping... |
| 18 | HuggingFace Hub | https://huggingface.co/ | Web/API/Repo | T13 | 500k+ models, 100k+ datasets, Spaces, Git-based versioning, Inference API... | Model/dataset ID → files, metadata, inference... | Free (Pro $9/mo)... | Active (2026-08-14 verified)... | Model licenses vary... | 2 | Central hub for ML... |
| 19 | GitHub Code Search | https://github.com/search | Web/API | T13 | Native code search across all public repos, regex, qualifiers (lang:, repo:, use... | Query → code snippets + file links... | Free... | Active (2026-08-14 verified)... | [ToS-RISK] rate limited... | 2 | Best for public code... |
| 20 | Sourcegraph | https://sourcegraph.com/ | Web/Tool | T13 | Universal code search + code intelligence (go-to-def, find refs) across private+... | Query → results with navigation... | Free (self-host) / Paid cloud... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 3 | Self-host for private code... |
| 21 | AST-grep (sg) | https://ast-grep.github.io/ | Repo/CLI | T13 | Structural code search (AST-based), multi-language, rewrite/fix patterns... | Pattern → matching code nodes... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 3 | Rust CLI, YAML rules... |
| 22 | SeaGOAT | https://github.com/kantord/SeaGOAT | Repo/Tool | T13 | Local semantic code search (embeddings), no cloud, works offline... | Natural language → code snippets... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 3 | HN 240pts, local-first... |
| 23 | Kaggle Datasets | https://www.kaggle.com/datasets | Web/API | T13 | 200k+ datasets, notebooks, competitions, community kernels, API... | Keyword → dataset + notebooks... | Free... | 404 HEAD (web works)... | Dataset licenses vary... | 2 | Best for ML datasets... |
| 24 | Google Dataset Search | https://datasetsearch.research.google.com/ | Web | T13 | Cross-repository dataset discovery via schema.org markup... | Keyword → dataset metadata... | Free... | Active (2026-08-14 verified)... | Index only... | 2 | Doesn't host data... |
| 25 | PapersWithCode | https://paperswithcode.com/ | Web/API | T13 | Paper + Code + Dataset + Results + Benchmarks all linked... | Paper/task → code repo + dataset... | Free... | Active (implied)... | Links to sources... | 2 | Best for reproducibility... |
| 26 | yt-dlp | https://github.com/yt-dlp/yt-dlp | Repo/CLI | T14 | 1000+ sites, metadata, subtitles, sponsorblock, format selection, active mainten... | URL → video/audio/subtitles + metadata... | Free... | Active (2026-08-14 verified)... | [ToS-RISK] respect robots.txt... | 2 | Gold standard downloader... |
| 27 | whisper.cpp | https://github.com/ggerganov/whisper.cpp | Repo/Tool | T14 | C/C++ Whisper port, fast, low memory, GPU (Metal/CUDA), multiple platforms... | Audio → transcript (SRT/VTT/JSON)... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 3 | HN 399pts, best local ASR... |
| 28 | faster-whisper | https://github.com/SYSTRAN/faster-whisper | Repo/Tool | T14 | CTranslate2 backend, 4x faster than Whisper, same accuracy, Python... | Audio → transcript + word timestamps... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 2 | Best Python ASR... |
| 29 | Distil-Whisper | https://github.com/huggingface/distil-whisper | Repo/Model | T14 | 6x faster, 49% smaller, near Whisper-large-v3 accuracy... | Audio → transcript... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 2 | HN 277pts, production ready... |
| 30 | WhisperX | https://github.com/m-bain/whisperX | Repo/Tool | T14 | Whisper + forced alignment + speaker diarization (pyannote)... | Audio → transcript + speakers + timestamps... | Free... | Active (implied)... | [CH�� D��NG PH��NG TH��]... | 3 | Need pyannote HF token... |
| 31 | Moonshine | https://github.com/moonshine-ai/moonshine | Repo/Model | T14 | Open-weights STT, higher accuracy than Whisper-large-v3, fast... | Audio → transcript... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 3 | HN 316pts, emerging... |
| 32 | Listen Notes | https://www.listennotes.com/ | Web/API | T14 | Best podcast search (3M+ podcasts, 200M+ episodes), transcripts, API... | Keyword → podcasts + episodes... | Free tier (API paid)... | 403 HEAD (API works)... | Public podcast data... | 2 | Best podcast discovery... |
| 33 | Podcast Index | https://podcastindex.org/ | Web/API | T14 | Open podcast index, value-for-value, transcripts, namespace... | Keyword → podcasts + episodes... | Free... | 403 HEAD (API works)... | Open index... | 2 | Decentralized alternative... |
| 34 | Class Central | https://www.classcentral.com/ | Web | T14 | MOOC aggregator (100k+ courses), reviews, ratings, personalization... | Subject → courses + reviews... | Free... | 403 HEAD (RSS works)... | Aggregator... | 1 | Best course discovery... |
| 35 | SpiderFoot | https://spiderfoot.net/ | Repo/Tool | T15 | OSINT automation framework, 200+ modules, passive+active, dark web, correlation... | Target → findings graph + report... | Free (HX paid)... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 3 | Best OSINT automation... |
| 36 | theHarvester | https://github.com/laramies/theharvester | Repo/CLI | T15 | Email, subdomain, IP, hostname from 20+ public sources, CLI... | Domain → emails, hosts, IPs... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 2 | Quick passive recon... |
| 37 | Maltego CE | https://www.maltego.com/ | Tool/Freemium | T15 | Link analysis, transforms, graph visualization, 12 entities free... | Entity → graph + transforms... | Free CE (12 entities)... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 3 | Visual investigation... |
| 38 | MISP | https://www.misp-project.org/ | Platform | T15 | Threat intel platform, STIX, sharing communities, correlation, API... | IOCs → events, attributes, correlations... | Free (self-host)... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 4 | Docker deploy, community feeds... |
| 39 | OpenCTI | https://opencti.io/ | Platform | T15 | Modern threat intel, graph-based, STIX2, MITRE ATT&CK, Docker... | IOCs → knowledge graph... | Free (self-host)... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 4 | Newer, better UI than MISP... |
| 40 | AlienVault OTX | https://otx.alienvault.com/ | Web/API | T15 | Community threat intel, pulses, API free, 100k+ users... | IP/domain/hash → pulses, IOCs... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 2 | Best free threat feeds... |
| 41 | Abuse.ch | https://abuse.ch/ | Web/API/Feeds | T15 | URLhaus, MalwareBazaar, FeodoTracker, SSLBL, ThreatFox - free feeds... | IOC → malware, URLs, C2, SSL certs... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 2 | Essential free feeds... |
| 42 | Shodan | https://www.shodan.io/ | Web/API | T15 | Internet-wide scanning, service detection, certs, vulns, API... | IP/port/query → hosts, services, vulns... | Free tier (100 results)... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 2 | Essential recon... |
| 43 | Censys | https://censys.io/ | Web/API | T15 | Internet scanning, certificates, hosts, API, research access... | Query → hosts, certs, services... | Free tier (250 credits)... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 2 | Good cert search... |
| 44 | crt.sh | https://crt.sh/ | Web/API | T15 | Certificate Transparency log search, subdomain discovery via certs... | Domain → certs, subdomains... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 1 | Best free subdomain enum... |
| 45 | Subfinder | https://github.com/projectdiscovery/subfinder | Repo/CLI | T15 | Passive subdomain enumeration, 50+ sources, fast, Golang... | Domain → subdomains... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 2 | Essential recon... |
| 46 | Amass | https://github.com/owasp-amass/amass | Repo/CLI | T15 | Passive + active subdomain enum, graph viz, OWASP... | Domain → subdomains + graph... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 3 | Comprehensive but slow... |
| 47 | NVD | https://nvd.nist.gov/ | Web/API | T15 | Official US vuln database, CVE, CVSS, CPE, API, CISA KEV integration... | CVE/keyword → vuln details... | Free... | 403 HEAD (API works)... | Public vuln data... | 2 | Use API... |
| 48 | CVE | https://cve.mitre.org/ | Web | T15 | CVE ID assignment, descriptions, references... | CVE ID → details... | Free... | Active (2026-08-14 verified)... | Public... | 1 | Source of truth... |
| 49 | Exploit-DB | https://www.exploit-db.com/ | Web | T15 | PoC exploits, papers, shellcodes, searchable... | CVE/software → exploits... | Free... | 403 HEAD (works)... | [CH�� D��NG PH��NG TH��]... | 2 | Offensive reference... |
| 50 | Nuclei | https://github.com/projectdiscovery/nuclei | Repo/CLI | T15 | Template-based vuln scanning, 5000+ templates, fast, extensible... | Target + templates → findings... | Free... | Active (implied)... | [CH�� D��NG PH��NG TH��]... | 3 | Essential scanner... |
| 51 | HaveIBeenPwned | https://haveibeenpwned.com/ | Web/API | T15 | Breach lookup (email, domain, password), k-anonymity API, free... | Email/domain → breaches... | Free... | Active (2026-08-14 verified)... | [CH�� D��NG PH��NG TH��]... | 1 | Best breach check... |


---

## TH��NG K�� THEO TR��C

| Trục | Số công cụ | % Tổng |
|------|------------|--------|
| T11 (Archive) | 6 | 12% |
| T12 (Business/Legal) | 10 | 21% |
| T13 (Code/Docs/Dataset) | 8 | 17% |
| T14 (Video/Audio/Course) | 10 | 21% |
| T15 (Gray Area) | 14 | 29% |
| **Tổng** | **48** | **100%** |

---

## TH��NG K�� THEO LO��I

| Loại | Số lượng |
|------|----------|
| Web/API | 18 |
| Repo/Tool/CLI | 20 |
| Platform | 2 |
| Dataset/API | 2 |
| Service | 1 |
| Model | 2 |
| Freemium | 2 |

---

## TH��NG K�� TUÂN TH��

| Nhãn | Số lượng |
|------|----------|
| [CH�� D��NG PH��NG TH��] | 18 |
| [NĐ-13/2023-VN] | 5 |
| [ToS-RISK] | 4 |
| [GDPR] | 3 |
| Public/Standard | 13 |

---

## L��U Ý QUAN TR��NG

1. **VN Government sites (VBPL, NOIP, LandInfo, Data.gov.vn)**: Cần browser automation (Playwright/Selenium) với cookie/auth để scrape đầy đủ dữ liệu
2. **403 Forbidden sites**: VnExpress, Vietstock, Voz, Otofun, Thuvienphapluat, Luatvietnam, npm, Listen Notes, Class Central, Podcast Index, Exploit-DB, NVD - có API hoặc RSS thay thế
3. **Connection failed**: LandInfo, Data.gov.vn, NOIP, VOV, Mua sắm công, Webtretho, Ahmia - cần kiểm tra DNS/SSL/VPN
4. **Rate limits**: Wayback (5 req/s), GitHub Code Search (10 req/min), Shodan (100 results free), Censys (250 credits), HIBP (1 req/1.5s)
5. **Self-host priority**: ArchiveBox, SpiderFoot, MISP, OpenCTI, Sourcegraph, SeaGOAT, Meilisearch, Qdrant, Ollama - chạy local để privacy + 0đ/tháng
