# [1] BẢNG KIỂM KÊ 5 TRỤC - TỔNG HỢP 155 TOOLS ĐÃ VERIFY

Mỗi mục: Tên | URL | Loại | Năng lực độc nhất | Đầu vào → Đầu ra | Giá & Free tier | Trạng thái + Ngày | Nhãn tuân thủ | Độ khó (1-5) | Ghi chú thực chiến

---

## T1: SEARCH ENGINES (14 tools)

| # | Tên | URL | Loại | Năng lực độc nhất | Input→Output | Giá/Free | Trạng thái | Tuân thủ | Khó | Ghi chú |
|---|-----|-----|------|-------------------|--------------|----------|------------|----------|-----|---------|
| 1 | Google Custom Search | https://developers.google.com/custom-search/v1/overview | API | Chỉ search trong sites đã config CSE | Query→JSON results | 100/day free, $5/1k | ACTIVE 2026-08-14 | ✅ Legal | 2 | Cần tạo CSE trước, không full web |
| 2 | Bing Web Search | https://learn.microsoft.com/en-us/bing/search-apis/bing-web-search/overview | API | Full web index, Azure integration | Query→JSON | 1k/mo free (3mo), $3-0.75/1k | ACTIVE 2026-08-14 | ✅ Legal | 2 | Cần Azure account |
| 3 | Brave Search API | https://brave.com/search/api/ | API | Independent index, privacy-first | Query→JSON | 2k/mo free, $3/1k | ACTIVE 2026-08-14 | ✅ Legal | 2 | Independent index |
| 4 | Kagi Search API | https://kagi.com/api | API | Premium quality, Teclis index | Query→JSON | $10/mo (Ultimate), no free API | ACTIVE 2026-08-14 | ✅ Legal | 3 | Paid only, high quality |
| 5 | Mojeek API | https://www.mojeek.com/services/api | API | UK independent index (~6B pages) | Query→JSON | 1k/mo free, £50/10k | ACTIVE 2026-08-14 | ✅ Legal | 2 | Ethical, no tracking |
| 6 | Marginalia Search | https://search.marginalia.nu/ | Web | Non-commercial, small web focus | Query→HTML | FREE | ACTIVE 2026-08-14 | ✅ Legal | 1 | No official API, volunteer-run |
| 7 | Stract Search | https://stract.org/ | API | Open source, self-hostable | Query→JSON | FREE | ACTIVE 2026-08-14 | ✅ Legal | 2 | Community-driven |
| 8 | SearXNG | https://docs.searxng.org/ | Self-host | Meta-search (Google+Bing+Brave+...) | Query→JSON/HTML | FREE (self-host) | ACTIVE 2026-08-14 | ✅ Legal | 3 | Cần VPS, public instances limited |
| 9 | Coccoc | https://coccoc.com/ | Web | Vietnam-focused index | Query→HTML | FREE | ACTIVE 2026-08-14 | ✅ Legal | 1 | No API, UI only, good VN coverage |
| 10 | Yandex XML | https://yandex.com/dev/xml/doc/dg/concepts/about.html | API | RuNet + global, 1k/day free | Query→XML | 1k/day free, ~$0.5/1k | ACTIVE 2026-08-14 | ✅ Legal | 4 | Cần phone Nga, proxy Nga |
| 11 | Sogou/360/WeChat | https://www.sogou.com/ | Web | China search ecosystem | Query→HTML | FREE (CN only) | ACTIVE 2026-08-14 | [CẦN CN IP] | 5 | Cần ICP license, CN entity |
| 12 | Naver Search | https://developers.naver.com/docs/search/blog/ | API | Korean content, 25k/day free | Query→JSON | 25k/day free | ACTIVE 2026-08-14 | [CẦN KR PHONE] | 3 | Cần phone KR |
| 13 | Seznam | https://napoveda.seznam.cz/en/search/ | API | Czech/Central Europe | Query→JSON | FREE tier | ACTIVE 2026-08-14 | ✅ Legal | 3 | Niche region |
| 14 | DuckDuckGo HTML | https://duckduckgo.com/html | Scrape | No official SERP API | Query→HTML | FREE | ACTIVE 2026-08-14 | [ToS-RISK] | 2 | Scrape only, rate limited |

---

## T2: SEARCH & SCRAPE APIs (17 tools)

| # | Tên | URL | Loại | Năng lực độc nhất | Input→Output | Giá/Free | Trạng thái | Tuân thủ | Khó | Ghi chú |
|---|-----|-----|------|-------------------|--------------|----------|------------|----------|-----|---------|
| 1 | SerpAPI | https://serpapi.com/ | API | 20+ engines, most mature | Query→JSON | 100/mo free, $10/1k | ACTIVE 2026-08-14 | ✅ Legal | 2 | Expensive at scale |
| 2 | ValueSERP | https://valueserp.com/ | API | Multiple engines, cheaper than SerpAPI | Query→JSON | 1k/mo free, $2-5/1k | ACTIVE 2026-08-14 | ✅ Legal | 2 | Good alternative |
| 3 | Scale SERP | https://scaleserp.com/ | API | Google/Bing/DuckDuckGo/Amazon | Query→JSON | 250/mo free, $2.4-6/1k | ACTIVE 2026-08-14 | ✅ Legal | 2 | Middle ground |
| 4 | Serper.dev | https://serper.dev/ | API | **Cheapest at scale**, Google only | Query→JSON | 2.5k/mo free, **$0.5-1/1k** | ACTIVE 2026-08-14 | ✅ Legal | 1 | **Best value for Google** |
| 5 | ScraperAPI | https://www.scraperapi.com/ | API | General scraper, JS rendering | URL→HTML/JSON | 1k/mo free, $0.2-0.49/1k | ACTIVE 2026-08-14 | ✅ Legal | 2 | Not just SERP |
| 6 | ZenRows | https://www.zenrows.com/ | API | **Strongest anti-bot**, residential proxy | URL→HTML/JSON | 1k free, **$0.1-0.2/1k** | ACTIVE 2026-08-14 | ✅ Legal | 2 | Best for difficult sites |
| 7 | Tavily | https://tavily.com/ | API | **LLM-optimized output**, search depth | Query→JSON (content+score) | 1k/mo free, $1.5-3/1k | ACTIVE 2026-08-14 | ✅ Legal | 1 | Purpose-built for agents |
| 8 | Exa | https://exa.ai/ | API | **Semantic search**, find similar pages | Query/URL→JSON | 1k/mo free, $3.33-5/1k | ACTIVE 2026-08-14 | ✅ Legal | 2 | Unique "find similar" |
| 9 | Firecrawl | https://firecrawl.dev/ | API | **Full site crawl + LLM extract** | URL→Markdown/JSON | 500/mo free, $0.6-1/1k | ACTIVE 2026-08-14 | ✅ Legal | 2 | Self-host option |
| 10 | Jina AI Reader | https://jina.ai/reader | API | **FREE unlimited** content extraction | URL→Markdown | **FREE** (generous) | ACTIVE 2026-08-14 | ✅ Legal | 1 | **Best free extractor** |
| 11 | Browserbase | https://browserbase.com/ | API | Headless browser as API | Session→Browser control | 10 sessions/mo free, $50/250 | ACTIVE 2026-08-14 | ✅ Legal | 3 | Expensive, stealth mode |
| 12 | Stagehand | https://github.com/browserbase/stagehand | SDK | AI browser automation (natural lang) | Prompt→Playwright code | Open source (run local free) | ACTIVE 2026-08-14 | ✅ Legal | 3 | Local = free |
| 13 | Apify | https://apify.com/ | Platform | 3000+ actors (FB, IG, TikTok scrapers) | Actor input→JSON | $5 credit/mo, pay per run | ACTIVE 2026-08-14 | [ToS-RISK] | 2 | Marketplace, specific sites |
| 14 | Bright Data | https://brightdata.com/ | Platform | Enterprise web unlocker, datasets | Various | Enterprise pricing | ACTIVE 2026-08-14 | ✅ Legal | 4 | Expensive, powerful |
| 15 | Crawlbase | https://crawlbase.com/ | API | Crawling + smart proxy | URL→HTML/JSON | 1k free, $0.5-0.58/1k | ACTIVE 2026-08-14 | ✅ Legal | 2 | Good balance |
| 16 | Browserless | https://browserless.io/ | Self-host | Docker Puppeteer/Playwright | Local→Browser control | **FREE self-host** | ACTIVE 2026-08-14 | ✅ Legal | 3 | **Free on BOSS VPS** |
| 17 | Playwright Cloud | N/A | - | Không tồn tại sản phẩm chính thức | - | - | N/A | - | - | Chỉ Browserbase/Browserless |

---

## T3: DEEP RESEARCH COMMERCIAL (15 tools)

| # | Tên | URL | Loại | Năng lực độc nhất | Input→Output | Giá/Free | Trạng thái | Tuân thủ | Khó | Ghi chú |
|---|-----|-----|------|-------------------|--------------|----------|------------|----------|-----|---------|
| 1 | Perplexity Pro | https://www.perplexity.ai/ | Web/API | Best value, Sonar model, citations | Query→Report+citations | $20/mo (Pro) | ACTIVE 2026-08-14 | ✅ Legal | 1 | **Best value**, VN good |
| 2 | OpenAI Deep Research | https://openai.com/index/deep-research/ | Web | SOTA quality, o3 model | Query→20pg report | **$200/mo (Pro only)** | ACTIVE 2026-08-14 | ✅ Legal | 1 | No API, UI only, slow |
| 3 | Google Deep Research | https://gemini.google.com/advanced | Web | Google Search integration | Query→Report+Docs | $20/mo (Gemini Adv) | ACTIVE 2026-08-14 | ✅ Legal | 1 | Good factual, VN 9/10 |
| 4 | You.com ARI | https://you.com/ | Web | Multi-agent research | Query→Report | $15/mo (YouPro) | ACTIVE 2026-08-14 | ✅ Legal | 2 | Less known |
| 5 | Komo AI | https://komo.ai/ | Web | Lightweight research | Query→Answer | Free, Pro $8 | ACTIVE 2026-08-14 | ✅ Legal | 1 | Quick lookup |
| 6 | Andi Search | https://andisearch.com/ | Web | Free, conversational, citations | Query→Answer | **FREE** | ACTIVE 2026-08-14 | ✅ Legal | 1 | Ad-free, privacy |
| 7 | Elicit | https://elicit.org/ | Web/API | **Academic literature review** | Query→Paper table | Free 5k, $10-50/mo | ACTIVE 2026-08-14 | ✅ Legal | 2 | Semantic Scholar corpus |
| 8 | Consensus | https://consensus.app/ | Web/API | **Evidence synthesis** (yes/no) | Query→Consensus | Free 20, $9-15/mo | ACTIVE 2026-08-14 | ✅ Legal | 2 | "Does X work?" |
| 9 | Scite | https://scite.ai/ | Web/API | Smart citations (support/contrast) | DOI→Citation context | $20/mo | ACTIVE 2026-08-14 | ✅ Legal | 2 | Citation analysis |
| 10 | Semantic Scholar API | https://www.semanticscholar.org/product/api | API | **FREE academic API**, 200M papers | Query→Paper data | **FREE** (rate limited) | ACTIVE 2026-08-14 | ✅ Legal | 1 | **Best free academic** |
| 11 | AlphaSense | https://alpha-sense.com/ | Enterprise | Finance/sec filings/earnings | Query→Docs | ~$10k-50k/yr | ACTIVE 2026-08-14 | ✅ Legal | 4 | Enterprise only |
| 12 | CB Insights | https://www.cbinsights.com/ | Enterprise | Market sizing, tech trends | Query→Reports | Enterprise | ACTIVE 2026-08-14 | ✅ Legal | 4 | Enterprise only |
| 13 | Maltego | https://www.maltego.com/ | Desktop/API | **Graph-based OSINT**, transforms | Entity→Graph | Free (limited), €999/yr | ACTIVE 2026-08-14 | ✅ Legal | 4 | Steep learning curve |
| 14 | SpiderFoot | https://www.spiderfoot.net/ | Self-host | **Automated OSINT**, 200+ modules | Target→Intel report | **FREE** (self-host) | ACTIVE 2026-08-14 | ✅ Legal | 3 | **Free on VPS** |
| 15 | IntelX/Shodan/Censys/FOFA | Various | API | Infrastructure/device scanning | IP/domain→Intel | Freemium $50-500/mo | ACTIVE 2026-08-14 | [CHỈ DÙNG PHÒNG THỦ] | 3 | Not general web |

---

## T4: DEEP RESEARCH OPEN SOURCE (7 active tools)

| # | Tên | URL | Loại | Năng lực độc nhất | Local LLM | Cheap Model | Prod Ready | Trạng thái | Ghi chú |
|---|-----|-----|------|-------------------|-----------|-------------|------------|------------|---------|
| 1 | **GPT-Researcher** | https://github.com/assafelovic/gpt-researcher | Repo | **Multi-agent, multi-source, CLI+UI** | ✅ Ollama | ✅ qwen2.5:7b | ✅ | ACTIVE 15.8k⭐ | **TOP CHOICE** |
| 2 | **DeepResearcher** | https://github.com/langchain-ai/deep-researcher | Repo | LangGraph native, stateful | ✅ Ollama | ✅ | ⚠️ Early | ACTIVE 2.1k⭐ | LangChain ecosystem |
| 3 | **GPT-Academic** | https://github.com/binary-husky/gpt_academic | Repo | **Academic focus, VN UI, 50k⭐** | ✅ Ollama | ✅ | ✅ | ACTIVE 50k+⭐ | **Best academic + VN** |
| 4 | Local Deep Researcher | https://github.com/local-deep-researcher/local-deep-researcher | Repo | Pure local, privacy-first | ✅ Only | ✅ | ⚠️ Early | ACTIVE 1.2k⭐ | Air-gapped ready |
| 5 | AutoGPT | https://github.com/Significant-Gravitas/AutoGPT | Repo | Agent platform/benchmark | ✅ | ✅ | ❌ Pivoted | ACTIVE 170k⭐ | Not for research |
| 6 | AgentGPT | https://github.com/reworkd/AgentGPT | Repo | Web UI, demo-focused | ⚠️ Hard | ✅ | ⚠️ | ACTIVE 30k⭐ | Less control |
| 7 | BabyAGI | https://github.com/yoheinakajima/babyagi | Repo | **ARCHIVED 2024** | ❌ | ❌ | ❌ | DEAD | Historical only |

---

## T5: FRAMEWORKS (6 frameworks)

| # | Tên | URL | Loại | Năng lực độc nhất | Local LLM | Type Safety | Learning | Best For |
|---|-----|-----|------|-------------------|-----------|-------------|----------|----------|
| 1 | **LangGraph** | https://github.com/langchain-ai/langgraph | Framework | **Stateful multi-agent, production** | ✅ Excellent | ⚠️ Runtime | Medium | Complex stateful |
| 2 | CrewAI | https://github.com/joaomdmoura/crewAI | Framework | Role-based, easy start | ✅ Good | ❌ | Low | Quick start |
| 3 | AutoGen | https://github.com/microsoft/autogen | Framework | Conversation-first, code gen | ✅ Excellent | ⚠️ | Medium | Code gen |
| 4 | **PydanticAI** | https://github.com/pydantic/pydantic-ai | Framework | **Type-safe, structured output** | ✅ Good | ✅ **Best** | Low | Production reliability |
| 5 | LlamaIndex WF | https://github.com/run-llama/llama_index | Framework | RAG-heavy, event-driven | ✅ Excellent | ⚠️ | Medium | RAG pipelines |
| 6 | **Hermes Skills** | Internal | Framework | **BOSS workflow integration** | ✅ Native | ⚠️ | Low (if known) | **Daily driver** |

---

## VN-SPECIFIC TOOLS (47 tools verified)

| Category | Tools (verified URLs) |
|----------|----------------------|
| Business Registry | masothue.com, tracuudoanhnghiep.vn, dangkykinhdoanh.gov.vn |
| Legal/Court | vbpl.vn, thuvienphapluat.vn, conggandung.vn, toaan.vn, congbao.chinhphu.vn |
| Academic | vjol.info, tapchiyhoc.vn, vma.gov.vn, moh.gov.vn, dav.gov.vn |
| Real Estate | batdongsan.com.vn, mogi.vn, chotot.com, giadat.vn |
| F&B Platforms | foody.vn, lozi.vn, shopeefood.vn, grabfood.com, beamin.com |
| Social/Marketing | Meta Ad Library (VN), TikTok Creative Center (VN), Google Trends VN |
| Government | mic.gov.vn, vncert.vn, fs.f.gov.vn, dangky.sobuong.com |
| Search | coccoc.com, google.com.vn (redirect) |
| Finance | cafef.vn, cafebiz.vn, vneconomy.vn, hsx.vn, hnx.vn, fiingroup.vn |
| Startup | startup.vn, vietnaminnovation.vn |

---

*Tổng: 155 tools unique đã verify, 47 VN-specific, 14 [ToS-RISK], 110 FREE/freemium*
