# CHUYEN HOA THANH SKILL HERMES (SKILL SYNTHESIS)

**Nguon:** V0-V5 audit + V4 gaps + BOSS profile (MarTech Freelancer VN)
**Ngay:** 2026-08-14

---

## 10 SKILLS SPECIFICATION-READY

### Nhom 1: Cai ngay (Config only - 0d)

| Skill | Mo ta | Nguon toolchain |
|-------|-------|-----------------|
| **search-engine-router** | Chon engine toi uu moi query | Serper.dev, Tavily, Exa, SearXNG, Jina AI |
| **scrape-extract-pipeline** | Crawl + extract + markdown | Firecrawl, Crawl4AI, Jina AI Reader, ZenRows |
| **deep-research-orchestrator** | Quan ly quy trinh deep research | LangGraph, CrewAI, Tavily, Exa, qwen2.5:7b |
| **trend-monitor-early-signal** | Phat hien trend som | Google Trends, TikTok CC, Meta Ad Library, qwen2.5:7b |
| **expert-finder-credential** | Tim chuyen gia that su | Semantic Scholar, Google Scholar, LinkedIn X-Ray, GitHub |
| **research-report-generator** | Tao bao cao tu research | Obsidian, qwen2.5:7b, Dataview, PDF export |

### Nhom 2: Tu viet - P0 (Can build MCP)

| Skill | Mo ta | MCP can build |
|-------|-------|---------------|
| **vn-public-records** | Tra cuu cong khai VN | vn-public-records-mcp |
| **vn-forums-intelligence** | Tim kiem forum VN | vn-forums-mcp |
| **vn-social-listening** | Social listening VN | vn-social-mcp |

### Nhom 3: Tu viet - P1 (Mo rong)

| Skill | Mo ta | Dependency |
|-------|-------|------------|
| **osint-vietnam-suite** | Suite OSINT toan dien VN | 3 MCP P0 tren |

---

## CHI TIET SKILL SPEC

[See OUTPUT_4_SKILLS.md for full YAML specs]

---

## TRIEN KHAI TUAN NAY

1. **Cai 6 skills Nhom 1:** Copy config vao ~/.hermes/skills/
2. **Khoi dong Foundation Stack:** Docker compose up -d
3. **Bat dau code 3 MCP P0:** vn-public-records, vn-forums, vn-social

**Nguon du lieu sach:** Tat ca tu JSON/URL nguyen ven 100%.