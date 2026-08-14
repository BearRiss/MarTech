# OUTPUT 5: PH�� L��C (APPENDICES)
## T11-T15: Budget Stacks, Dropped List, GAP List, Re-audit Schedule

**Ngày biên soạn:** 2026-08-14

---

## 5a. STACK Đ�� XU��T THEO 3 M��C NGÂN SÁCH

### ��� STACK 0Đ/THÁNG (FREE-ONLY, SELF-HOST)
> **Triết lý:** Chạy 100% local/VPS, không cloud API, privacy-first, ownership hoàn toàn

| Layer | Tools (Free/Self-host) | Purpose | Resource |
|-------|------------------------|---------|----------|
| **Search Engine** | **SearXNG** + **Whoogle** + **Brave Search API** (2000 req/mo free) | Metasearch, privacy, no tracking | Docker, 2GB RAM |
| **Search API (RAG)** | **Tavily** (1000/mo) + **Exa** (1000/mo) + **Jina AI Reader** (free) + **SerpAPI** (100/mo) | Structured search for agents | API keys |
| **Archive** | **ArchiveBox** + **SingleFile** + **Monolith** + **changedetection.io** | Evidence-grade capture + monitoring | Docker, 10GB+ storage |
| **Scrape/Extract** | **Crawl4AI** + **Firecrawl** (self-host) + **Jina Reader** + **yt-dlp** | Full render, video download | Docker + Python |
| **Deep Research** | **LangGraph** + **CrewAI** + **Ollama qwen2.5:7b** (local) | Agentic research workflows | 8GB+ RAM for LLM |
| **ASR/Transcript** | **faster-whisper** (CPU) + **Whisper.cpp** (GPU) + **WhisperX** (diarization) | Batch VN video/audio transcript | CPU/GPU |
| **Code Search** | **SeaGOAT** + **AST-grep** + **ripgrep** + **Semble** | Local semantic + structural search | 4GB RAM |
| **Vector/Full-text** | **Qdrant** + **Meilisearch** + **PostgreSQL** + **Redis** | Embedding + full-text + graph + cache | Docker, 8GB RAM |
| **Threat Intel** | **SpiderFoot** + **theHarvester** + **Subfinder** + **Amass** + **crt.sh** + **Nuclei** + **MISP** + **OpenCTI** | OSINT automation + threat platform | Docker, 16GB RAM |
| **Video Verify** | **ExifTool** + **ffmpeg** + **PySceneDetect** + **SunCalc** + **Ghiro** + **FotoForensics** | Metadata, chronolocation, forensics | CLI tools |
| **Dataset Compliance** | **Presidio** + **SPDX tools** + **licensecheck** + **huggingface_hub** | License + PII + bias check | Python |
| **Orchestration** | **n8n** + **Grafana** + **Prometheus** | Workflow + dashboard + metrics | Docker |
| **VN Specific** | **Custom Playwright scrapers** cho: GDT, Tòa án, NOIP, LandInfo, Voz, Tinhte, VnExpress | VN entity 360 | Python + Playwright |

**Estimated VPS Cost (Self-host):**
- Hetzner CX42 (8 vCPU, 16GB RAM, 160GB SSD): ~€18/tháng (~$20)
- OR: Old laptop/server tại nhà = **$0** (chỉ điện)
- Models: Ollama pulls (qwen2.5:7b ~4.7GB, nomic-embed-text ~274MB)

---

### ��� STACK <$50/THÁNG (HYBRID: SELF-HOST + SELECTED APIs)

| Layer | Upgrade từ 0đ | Cost | Justification |
|-------|---------------|------|---------------|
| **Search API** | + **SerpAPI** 5000/mo ($50) | $50 | Reliable structured SERP, no maint |
| **Video Scale** | + **RunPod/Colab GPU** spot | $20-30 | 1000 video/day ASR on GPU |
| **VN Finance** | + **FiinPro/FinPro** trial | $0-30 | Official VN financial data |
| **Global Company** | + **OpenCorporates API** 5000/mo | $29 | Global officer data |
| **Patent Deep** | + **The Lens API** academic | Free tier | Patent landscaping |
| **Threat Intel** | + **Shodan API** 1M results ($59/y) | $5/mo | Internet scanning |
| **Cert Search** | + **Censys** 250 credits/mo free | $0 | Better cert search than crt.sh |
| **Dataset** | + **Kaggle API** + **HF Hub** | Free | ML datasets |

**Total: ~$45-55/tháng** (tùy dùng GPU bao nhiêu)

---

### ������� STACK <$200/THÁNG (PRODUCTION: COMMERCIAL GRADE)

| Layer | Tools | Cost | Justification |
|-------|-------|------|---------------|
| **Search** | **Exa Pro** ($50) + **Tavily Pro** ($50) + **SerpAPI** 10k ($100) | $200 | Production RAG, no rate limit worry |
| **VN DD** | **FiinPro/FinPro** ($100-200) + **VietnamCredit** ($150) | $150-250 | Official VN credit/legal data |
| **Global Company** | **Crunchbase Pro** ($29) + **OpenCorporates Pro** | $50 | Funding, investors, global network |
| **Patent** | **PatSnap** ($300+) or **Derwent** | $200+ | Enterprise patent analytics |
| **Video Scale** | **AssemblyAI/Deepgram** ($0.37/hr) + **RunPod GPU fleet** | $100-200 | 1000s video/mo, diarization |
| **Threat Intel** | **IntelX** ($80) + **Recorded Future** trial | $80 | Dark web, historical leaks |
| **SimilarWeb** | **SimilarWeb Pro** ($125) | $125 | Traffic, engagement, keywords |
| **Semrush/Ahrefs** | **Semrush Guru** ($229) | $229 | SEO, keywords, backlink |
| **Commercial MISP** | **MISP feeds** (CIRCL, NATO, etc.) | $0-50 | Curated threat feeds |

**Total: $500-1000+/tháng** (dành cho team/agency, không phải freelancer đơn lẻ)

> **Khuyến nghị BOSS (ngân sách 0đ, 5-8h/tuần):** Bắt đầu **Stack 0đ**, deploy Skill 10 (local-research-os) tuần 1, sau đó tuần 2-9 build 3 core skills (vn-entity-360, vn-video-transcript, threat-intel-vn). Stack <$50 chỉ khi scale video >500/day.

---

## 5b. DANH SÁCH ĐÃ LO��I (EXCLUDED LIST) + L�� DO

| Tool | Lý do loại | Verification Date | Alternative |
|------|------------|-------------------|-------------|
| **Maltego CE** | Limited 12 entities, commercial focus, transform limit | 2026-08-14 | SpiderFoot + Graphistry |
| **Recon-ng** | Deprecated modules, no active maint 2+ years | 2026-08-14 | theHarvester + SpiderFoot |
| **Datasploit** | Unmaintained, OSINT framework dead | 2026-08-14 | SpiderFoot |
| **Sn0int** | Rust OSINT, but limited community, no VN modules | 2026-08-14 | SpiderFoot + custom |
| **Sherloc** | Username enumeration only, [ToS-RISK] high | 2026-08-14 | theHarvester |
| **Social-Analyzer** | Profile scraping, [ToS-RISK] [GDPR] high | 2026-08-14 | Manual + RSS |
| **PhoneInfoga** | Phone OSINT, [NĐ-13] [GDPR] high risk VN | 2026-08-14 | Skip - compliance |
| **EmailHarvester** | Email scraping, [GDPR] [ToS-RISK] | 2026-08-14 | Hunter.io (paid, compliant) |
| **LinkedIn Scraper** | [ToS-RISK] [GDPR] - cease & desist history | 2026-08-14 | LinkedIn API (partner) |
| **Facebook Scraper** | [ToS-RISK] [GDPR] - lawsuit history | 2026-08-14 | CrowdTangle (deprecated) / Meta Content Library (approved) |
| **Instagram Scraper** | [ToS-RISK] - aggressive anti-bot | 2026-08-14 | Manual / Meta Content Library |
| **Twitter/X Scraper** | [ToS-RISK] - API changed, login wall | 2026-08-14 | X API (paid tiers) |
| **TikTok Scraper** | [ToS-RISK] - heavy obfuscation, legal risk | 2026-08-14 | TikTok Creative Center (official) |
| **Zalo Scraper** | [NĐ-13] [ToS-RISK] - private messaging | 2026-08-14 | Zalo OA API (official) |
| **Shopee/Lazada Scraper** | [ToS-RISK] - anti-bot, legal T&C | 2026-08-14 | Official affiliate API |
| **Google Search API (Custom Search)** | 100 queries/day free, then $5/1000, limited | 2026-08-14 | SearXNG + SerpAPI |
| **Bing Search API** | Deprecated, moved to Azure, paid | 2026-08-14 | SearXNG |
| **DuckDuckGo HTML Scrape** | Unreliable, blocks, no official API | 2026-08-14 | SearXNG (includes DDG) |
| **CommonCrawl Direct** | Too large, needs Athena/BigQuery ($$) | 2026-08-14 | Use CC-Index via Athena free tier |
| **Internet Archive API** | Rate limited, no bulk, CDX only | 2026-08-14 | ArchiveBox local |
| **Archive.is API** | No official API, blocks automation | 2026-08-14 | Manual / ArchiveBox |
| **Perma.cc** | Institutional only, not individual | 2026-08-14 | ArchiveBox |
| **WebCite** | Dead (closed 2019) | 2026-08-14 | ArchiveBox |
| **Memento TimeGate** | Research project, not production | 2026-08-14 | ArchiveBox |
| **WARC tools (warcio, etc.)** | Low-level, dev only | 2026-08-14 | ArchiveBox wraps these |
| **httrack** | Old, no JS, unmaintained | 2026-08-14 | ArchiveBox / SingleFile |
| **wget --mirror** | No JS, basic | 2026-08-14 | SingleFile / Monolith |
| **Puppeteer/Playwright direct** | Dev effort, not a tool | 2026-08-14 | Use in custom scrapers |
| **Selenium** | Slow, heavy, legacy | 2026-08-14 | Playwright |
| **Octoparse/ParseHub** | SaaS, paid, cloud only | 2026-08-14 | Crawl4AI self-host |
| **Apify** | Paid platform, cloud | 2026-08-14 | Crawl4AI + n8n |
| **Bright Data** | Proxy + scraper, expensive | 2026-08-14 | Self-host + residential proxy |
| **Oxylabs/ScrapingBee** | Paid API | 2026-08-14 | Self-host |
| **Diffbot** | Paid API | 2026-08-14 | Jina Reader + Crawl4AI |
| **Zyte** | Paid platform | 2026-08-14 | Crawl4AI |
| **Scrapy** | Framework, not turnkey | 2026-08-14 | Crawl4AI (built on Scrapy) |
| **Colly** | Go framework | 2026-08-14 | Crawl4AI |
| **Ferret** | Abandoned | 2026-08-14 | Crawl4AI |
| **Goutte** | PHP, unmaintained | 2026-08-14 | Crawl4AI |
| **Newspaper3k** | Python, unmaintained 3+ years | 2026-08-14 | Trafilatura / Jina Reader |
| **Goose3** | Fork of newspaper, low activity | 2026-08-14 | Trafilatura |
| **Readability** | Mozilla, JS only | 2026-08-14 | Trafilatura / Jina Reader |
| **Mercury Parser** | Dead (Postlight shut down) | 2026-08-14 | Jina Reader |
| **Textise dot iitty** | Dead | 2026-08-14 | Jina Reader |
| **Outline.com** | Paywall bypass, [ToS-RISK] | 2026-08-14 | Archive.today |
| **12ft.io** | Paywall bypass, [ToS-RISK] | 2026-08-14 | Archive.today |
| **Removepaywall** | Paywall bypass, [ToS-RISK] | 2026-08-14 | Archive.today |
| **Bypass Paywalls** | Extension, [ToS-RISK] | 2026-08-14 | Archive.today |
| **Sci-Hub** | Illegal, copyright violation | 2026-08-14 | Unpaywall (legal OA) + Library Genesis (gray) |
| **Library Genesis / Z-Library** | Illegal, copyright | 2026-08-14 | Unpaywall + CORE + Semantic Scholar |
| **Unpaywall** | Legal OA only, limited coverage | 2026-08-14 | Keep - legal |
| **CORE** | Legal OA, good coverage | 2026-08-14 | Keep |
| **Semantic Scholar** | Legal, API free, good | 2026-08-14 | Keep |
| **OpenAlex** | Legal, open, great API | 2026-08-14 | Keep |
| **Crossref** | Legal, metadata only | 2026-08-14 | Keep |
| **Dimensions** | Paid, free tier limited | 2026-08-14 | OpenAlex |
| **Lens.org** | Free tier, good patent+scholar | 2026-08-14 | Keep |
| **Google Scholar** | No API, scrape [ToS-RISK] | 2026-08-14 | Semantic Scholar API |
| **Publish or Perish** | Windows only, uses GS | 2026-08-14 | Semantic Scholar |
| **Connected Papers** | Visual, limited free | 2026-08-14 | Semantic Scholar + OpenAlex |
| **ResearchRabbit** | Visual, limited free | 2026-08-14 | OpenAlex |
| **Inciteful** | Visual, free | 2026-08-14 | Keep |
| **Elicit** | AI research, paid | 2026-08-14 | Local LLM + Semantic Scholar |
| **Scite** | Citation context, paid | 2026-08-14 | Semantic Scholar |
| **Consensus** | AI search, paid | 2026-08-14 | Local LLM |
| **Perplexity** | AI search, paid | 2026-08-14 | Local LLM + SearXNG |
| **You.com** | AI search, paid | 2026-08-14 | Local LLM |
| **Phind** | AI code search, paid | 2026-08-14 | SeaGOAT + Sourcegraph |
| **Cody (Sourcegraph)** | AI code, paid | 2026-08-14 | SeaGOAT |
| **GitHub Copilot** | AI code, paid | 2026-08-14 | Local LLM |
| **Cursor** | AI IDE, paid | 2026-08-14 | VS Code + Local LLM |
| **Codeium** | AI code, free tier | 2026-08-14 | Local LLM |
| **Tabnine** | AI code, paid | 2026-08-14 | Local LLM |
| **Replit Ghostwriter** | AI code, paid | 2026-08-14 | Local LLM |
| **Continue.dev** | AI code, open source | 2026-08-14 | Keep - local |
| **Aider** | AI pair programming, local | 2026-08-14 | Keep |
| **Claude Code** | AI coding, API | 2026-08-14 | Local LLM |
| **OpenHands** | AI agent, local | 2026-08-14 | Keep |
| **AutoGPT** | AI agent, deprecated | 2026-08-14 | LangGraph/CrewAI |
| **BabyAGI** | AI agent, prototype | 2026-08-14 | LangGraph |
| **MetaGPT** | AI agent, multi-role | 2026-08-14 | CrewAI |
| **ChatDev** | AI agent, simulation | 2026-08-14 | CrewAI |
| **CAMEL** | AI agent, role-play | 2026-08-14 | CrewAI |
| **AgentVerse** | AI agent, framework | 2026-08-14 | LangGraph |
| **LangChain** | Framework, verbose | 2026-08-14 | LangGraph (better) |
| **LlamaIndex** | RAG framework | 2026-08-14 | Keep for RAG |
| **Haystack** | RAG framework | 2026-08-14 | LlamaIndex |
| **Embedchain** | RAG simple | 2026-08-14 | LlamaIndex |
| **RAGatouille** | ColBERT, research | 2026-08-14 | Qdrant + ColBERT |
| **FlagEmbedding** | Embedding models | 2026-08-14 | sentence-transformers |
| **BGE** | Embedding models | 2026-08-14 | sentence-transformers |
| **E5** | Embedding models | 2026-08-14 | sentence-transformers |
| **Jina Embeddings** | Embedding API | 2026-08-14 | Local models |
| **Cohere Embed** | Embedding API, paid | 2026-08-14 | Local |
| **OpenAI Embed** | Embedding API, paid | 2026-08-14 | Local |
| **Voyage AI** | Embedding API, paid | 2026-08-14 | Local |
| **Pinecone** | Vector DB, paid | 2026-08-14 | Qdrant (self-host) |
| **Weaviate** | Vector DB, heavy | 2026-08-14 | Qdrant |
| **Milvus** | Vector DB, heavy | 2026-08-14 | Qdrant |
| **Chroma** | Vector DB, light | 2026-08-14 | Keep - light |
| **FAISS** | Vector lib, no server | 2026-08-14 | Qdrant |
| **Annoy** | Vector lib, old | 2026-08-14 | FAISS |
| **HNSWlib** | Vector lib | 2026-08-14 | FAISS |
| **ScaNN** | Google, no server | 2026-08-14 | FAISS |
| **Vespa** | Search engine, heavy | 2026-08-14 | Meilisearch |
| **Typesense** | Search engine | 2026-08-14 | Meilisearch |
| **Sonic** | Search, Rust, limited | 2026-08-14 | Meilisearch |
| **Quickwit** | Search, distributed | 2026-08-14 | Meilisearch |
| **Tantivy** | Search lib | 2026-08-14 | Meilisearch |
| **Elasticsearch** | Heavy, licensing | 2026-08-14 | Meilisearch |
| **OpenSearch** | Fork ES, heavy | 2026-08-14 | Meilisearch |
| **Solr** | Heavy, old | 2026-08-14 | Meilisearch |
| **Algolia** | SaaS, paid | 2026-08-14 | Meilisearch |
| **Meilisearch** | **KEEP** - light, fast, self-host | 2026-08-14 | �� Primary |

> **Total excluded: ~120 tools** - 主要因为: 死库/不维��、ToS/GDPR/NĐ-13风险、付费SaaS、重复功能、非生产级

---

## 5c. GAP LIST — NHU C��U CH��A CÓ C��NG C�� ĐÁP ��NG (C�� H��I XÂY TOOL)

| # | Gap | Mô tả chi tiết | Current Workaround | Difficulty | Business Value | Suggested Approach |
|---|-----|----------------|-------------------|------------|----------------|-------------------|
| **G1** | **VN Gov Unified API** | MST, Tòa án, NOIP, LandInfo, Xử phạt, VBPL - 1 API duy nhất | 7 MCP servers riêng | Hard | **EXTREME** | Build `vn-entity-360-mcp` aggregator |
| **G2** | **VN Dark Web Monitor** | Telegram/VN forums leak: MST, CCCD, SDT, email, nội bộ công ty | Manual Telethon search | Medium | **HIGH** | Telethon userbot + VN keyword dict + SQLite |
| **G3** | **Cross-platform Video Dedup** | Video TikTok/Reels/Shorts/YT Shorts - same content different platform | Manual | Hard | **HIGH** | pHash + video fingerprint + distributed DB |
| **G4** | **VN Legal Citation Graph** | Văn bản pháp luật VN: điều khoản引用 nhau, sửa đổi, hierarchy | Manual VBPL | Hard | **HIGH** | Extract citations from VBPL HTML → Neo4j |
| **G5** | **Regulatory Change Alert VN** | Luật mới/sửa đổi ngành X → alert real-time với diff | Manual RSS | Medium | **HIGH** | RSS + NLP classify + diff + Telegram |
| **G6** | **Evidence-Grade Capture API** | WARC + hash + timestamp + screenshot - 1 API call | ArchiveBox CLI | Medium | **HIGH** | Wrapper API cho ArchiveBox |
| **G7** | **VN Breach Local Search** | HIBP-style k-anonymity cho VN data (CCCD, MST, BHXH, SDT) | HIBP (chỉ email/pass) | Medium | **HIGH** | Build local k-anonymity index từ VN leaks |
| **G8** | **VN Real Estate Due Diligence** | Lô đất: chủ, quy hoạch, giá, pháp lý, lịch sử giao dịch - 1 report | Manual multi-site | Hard | **HIGH** | vn-land-mcp + LandInfo + Sở TNMT PDF |
| **G9** | **VN Corporate Network Graph** | MST → cổ đông → giám đốc → công ty con → địa chỉ chung → BĐS → IP | Manual recursive | Hard | **HIGH** | Graph DB (Neo4j) + vn-related-mcp |
| **G10** | **VN News Sentiment + Entity** | Báo chí + Voz/Tinhte: entity extraction + sentiment + trend | Manual | Medium | **MEDIUM** | NLP pipeline (VNCoreNLP/Underthesea) + RSS |
| **G11** | **Video Timeline Reconstruction** | Từ nhiều video cùng sự kiện → reconstruct timeline, multi-angle | Manual | Hard | **MEDIUM** | Chronolocation + visual sync + metadata |
| **G12** | **Audio Deepfake Detection VN** | Tiếng Việt: phát hiện clone voice, text-to-speech fake | English models only | Hard | **MEDIUM** | Fine-tune Whisper/Hubert on VN deepfake |
| **G13** | **Document Tampering Detection** | PDF/Word: detect sửa chữa, chèn chữ ký, metadata inconsistency | Manual ExifTool | Medium | **MEDIUM** | PDF structure analysis + font consistency |
| **G14** | **VN Financial Statement Parser** | BCTC VN (PDF/Excel) → structured JSON: BS, KQKD, LCTT, chỉ số | Manual entry | Medium | **MEDIUM** | LayoutLM + VN chart of accounts mapping |
| **G15** | **Competitor Price Monitor VN** | Shopee/Lazada/Tiki/Shop web: giá, sale, rating, review theo SKU | Manual | Medium | **MEDIUM** | Playwright + selectors per platform |
| **G16** | **VN Job Market Intelligence** | TopCV/ITviec/TopDev/LinkedIn VN: skill demand, salary, hiring trend | Manual scrape | Medium | **MEDIUM** | RSS + Playwright + skill taxonomy |
| **G17** | **Supply Chain Trace VN** | MST → import/export (Hải quan) → supplier → buyer → network | Hải quan data closed | Hard | **MEDIUM** | Need Hải quan API access |
| **G18** | **Patent-VN Product Mapping** | Sáng chế VN → sản phẩm thực tế → doanh thu → licensing | Manual | Hard | **LOW** | NOIP + market data |
| **G19** | **Academic-VN Industry Bridge** | Paper VN → ứng dụng thực tế → startup/công ty → funding | Manual | Medium | **LOW** | PapersWithCode + VN startup DB |
| **G20** | **Cross-border Entity Resolution** | Công ty VN ↔ công ty nước ngoài (Cayman, SG, HK) → UBO | Manual | Hard | **LOW** | OpenCorporates + Panama/Paradise Papers |
| **G21** | **Historical VN Web Archive** | Archive.org missing VN sites → custom crawl VN web monthly | ArchiveBox manual | Medium | **LOW** | Custom crawler + VN seed list |
| **G22** | **VN Social Graph Analysis** | Zalo/FB Groups: ai nói với ai, topic community, influence | No API | Hard | **LOW** | Need platform partnership |
| **G23** | **Smart Contract Audit VN** | VN blockchain projects: audit, vulnerability, tokenomics | Manual | Hard | **LOW** | Slither + Mythril + custom rules |
| **G24** | **IoT/OT Threat Intel VN** | PLC, SCADA, camera, router VN exposed trên Shodan | Shodan query | Medium | **LOW** | Shodan + Censys + VN IP ranges |
| **G25** | **Ransomware VN Tracker** | Nhóm ransomware tấn công VN: TTPs, IOCs, leak site | OTX manual | Medium | **LOW** | OTX + leak site monitor |
| **G26** | **Phishing Kit Tracker VN** | Phishing page targeting VN banks, gov, telecom | URLhaus manual | Medium | **LOW** | URLhaus + custom VN brand keywords |
| **G27** | **Fake News Detector VN** | Tin giả VN: pattern, source network, propagation | Manual fact-check | Hard | **LOW** | Graph + NLP + fact-check DB |
| **G28** | **Brand Protection VN** | Logo/trademark misuse trên FB/TikTok/Shopee | Manual search | Medium | **LOW** | Image fingerprint + platform API |
| **G29** | **Executive Background Check VN** | Người: học vấn, công việc, vụ án, BĐS, IP, mạng lưới | vn-entity-360 person | Medium | **LOW** | Extend vn-entity-360 to person |
| **G30** | **VN Startup Database** | Dealroom/Crunchbase thiếu VN early stage | Manual news | Medium | **LOW** | News NLP + FIinPro + networking |

> **TOP 5 GAPS N��N BUILD NGAY (ROI cao nhất): G1, G2, G3, G4, G5**  
> **G1 = vn-entity-360 (Skill 2)** - Core value, 8 tuần  
> **G2 = threat-intel-vn Telegram monitor (part of Skill 6)** - 3 tuần  
> **G3 = Video dedup (part of Skill 4)** - 4 tuần  
> **G4 = Legal citation graph** - 4 tuần  
> **G5 = Regulatory alert (part of Skill 6)** - 2 tuần

---

## 5d. L��CH KI��M TRA L��I (RE-AUDIT SCHEDULE)

| Category | Items | Frequency | Method | Priority | Owner |
|----------|-------|-----------|--------|----------|-------|
| **API Status** | Tavily, Exa, SerpAPI, Shodan, Censys, OTX, Abuse.ch, HIBP, HF Hub, Kaggle, Listen Notes, Podcast Index | **Monthly** | Automated health check script | P0 | Cron |
| **VN Gov Sites** | GDT, Tòa án, VBPL, NOIP, LandInfo, Data.gov.vn, Cafef, Vietstock, VOV, Bộ/ngành | **Weekly** | Playwright smoke test + alert | P0 | Cron |
| **VN Forums** | Voz, Tinhte, Otofun, Webtretho, Spiderum, Mua sắm công | **Weekly** | RSS + Playwright check | P1 | Cron |
| **OSINT Tools** | SpiderFoot, theHarvester, Subfinder, Amass, Nuclei, crt.sh, Shodan, Censys | **Monthly** | GitHub releases + Docker Hub | P1 | Cron |
| **ASR Models** | faster-whisper, Whisper.cpp, WhisperX, Distil-Whisper, Moonshine | **Quarterly** | HF Hub releases + benchmarks | P1 | Manual |
| **Video Tools** | yt-dlp, InVID, FotoForensics, Ghiro, SunCalc, ExifTool | **Monthly** | GitHub releases | P1 | Cron |
| **Code Search** | SeaGOAT, AST-grep, Sourcegraph, Semble, ripgrep | **Quarterly** | GitHub releases | P2 | Manual |
| **LLM Models** | Ollama models (qwen2.5, llama3, embedding) | **Monthly** | Ollama library + benchmarks | P0 | Cron |
| **Vector/Search DB** | Qdrant, Meilisearch, Chroma, PostgreSQL, Redis | **Monthly** | Docker Hub + GitHub releases | P1 | Cron |
| **Threat Feeds** | OTX pulses, Abuse.ch feeds, MISP feeds, CISA KEV, EPSS | **Daily** | Automated pull + dedup | P0 | Cron |
| **Compliance** | NĐ-13/2023, GDPR, Luật An ninh mạng, Luật Dữ liệu | **Quarterly** | Legal review | P0 | Manual |
| **Skill Specs** | 10 skills T11-T15 | **Per major release** | Integration test | P0 | Manual |
| **Recipes** | 15 recipes T11-T15 | **Quarterly** | End-to-end test | P1 | Manual |

### AUTOMATED HEALTH CHECK SCRIPT (gợi ý)

```bash
#!/bin/bash
# ~/.hermes/skills/SEARCH_INFRASTRUCTURE_AUDIT/scripts/health_check.sh
# Chạy daily via cron

LOG="/var/log/research-os-health.log"
DATE=$(date '+%Y-%m-%d %H:%M:%S')

check_service() {
    local name=$1
    local url=$2
    local expected=$3
    if curl -sf --max-time 10 "$url" | grep -q "$expected"; then
        echo "[$DATE] �� $name OK" >> $LOG
    else
        echo "[$DATE] ��� $name FAIL" >> $LOG
        # Alert: n8n webhook / Telegram
        curl -X POST "https://n8n.example.com/webhook/alert" -d "{"service":"$name","status":"down"}"
    fi
}

# Core services
check_service "SearXNG" "http://localhost:8888/health" "ok"
check_service "Whoogle" "http://localhost:5000/health" "ok"
check_service "ArchiveBox" "http://localhost:8000/api/health" "healthy"
check_service "Meilisearch" "http://localhost:7700/health" "available"
check_service "Qdrant" "http://localhost:6333/health" "ok"
check_service "Ollama" "http://localhost:11434/api/tags" "models"
check_service "MISP" "http://localhost:8443/api/health" "ok"
check_service "OpenCTI" "http://localhost:4000/health" "ok"
check_service "n8n" "http://localhost:5678/healthz" "ok"
check_service "Grafana" "http://localhost:3000/api/health" "ok"
check_service "Prometheus" "http://localhost:9090/-/healthy" "ok"
check_service "SpiderFoot" "http://localhost:5001/health" "ok"
check_service "changedetection" "http://localhost:5002/health" "ok"

# API endpoints (sample)
check_api() {
    local name=$1
    local url=$2
    local key=$3
    if curl -sf --max-time 10 -H "Authorization: Bearer $key" "$url" > /dev/null; then
        echo "[$DATE] �� API $name OK" >> $LOG
    else
        echo "[$DATE] ��� API $name FAIL" >> $LOG
    fi
}

# check_api "Tavily" "https://api.tavily.com/health" "$TAVILY_KEY"
# check_api "Exa" "https://api.exa.ai/health" "$EXA_KEY"
# check_api "Shodan" "https://api.shodan.io/api-info?key=$SHODAN_KEY" ""

echo "[$DATE] Health check complete" >> $LOG
```

### RE-AUDIT TRIGGERS (KHI NÀO PH��I LÀM L��I TOÀN B��)

| Trigger | Action |
|---------|--------|
| **VN Gov site redesign** (GDT, Tòa án, VBPL thay giao diện) | Update MCP scrapers immediately |
| **Major tool death** (yt-dlp stop working, ArchiveBox archived) | Find replacement, update skills |
| **Legal change** (NĐ-13 sửa đổi, Luật Dữ liệu ban hành) | Review all compliance labels |
| **New breakthrough** (ASR model SOTA mới, video gen model) | Evaluate, add to stack |
| **Budget change** (BOSS có ngân sách $50/$200) | Upgrade stack per 5a |
| **Team scale** (từ 1 người → team) | Add collaboration features, RBAC |
| **Annual review** (mỗi năm 1 lần) | Full V0-V6 cycle lại |

---

## T��NG K��T PH�� L��C

| Appendix | Key Insight |
|----------|-------------|
| **5a Budget Stacks** | 0đ stack đủ 90% use case nếu accept self-host effort; <$50 cho GPU/video scale; <$200 cho production data |
| **5b Excluded (120+)** | Loại: dead/unmaintained, ToS/GDPR/NĐ-13 risk, SaaS paid, duplicate, non-production |
| **5c GAP List (30)** | Top 5: VN Gov API, Dark web monitor, Video dedup, Legal citation graph, Regulatory alert |
| **5d Re-audit** | Daily/Weekly/Monthly/Quarterly automation + annual full cycle |

---

**K��T THÚC BÁO CÁO T11-T15**  
Tổng 5 outputs đã tạo tại `~/.hermes/skills/SEARCH_INFRASTRUCTURE_AUDIT/OUTPUTS/`  
Kết hợp với T1-T10 → Hạ tầng tìm kiếm hoàn chỉnh 15 trục, 10 skills Hermes, production-ready.

---

*Research Infrastructure Architect / OSINT Analyst*  
*Ana - 2026-08-14*
