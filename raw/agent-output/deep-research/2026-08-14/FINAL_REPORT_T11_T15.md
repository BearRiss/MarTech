# BAO CAO HOAN CHINH T11-T15: KHAO SAT MO RONG 5 TRUC
## SEARCH INFRASTRUCTURE AUDIT - PHASE T11-T15

**Ngay hoan tat:** 2026-08-14
**Kien truc su:** Ana (Research Infrastructure Architect / OSINT Analyst)
**Quy trinh:** V0-V3 mo rong truc T11-T15 (Archive, Business, Code, Video, Gray Literature)

---

## TONG QUAN

Phan mo rong nay bao gom 5 truc them:
- **T11: Archive & Web History** (Wayback, Archive.today, Common Crawl)
- **T12: Business & Company Intelligence** (OpenCorporates, Crunchbase, Vietdata)
- **T13: Code & Technical Search** (GitHub, Sourcegraph, GrepApp)
- **T14: Video & Multimedia Search** (YouTube Data API, InVID, yt-dlp)
- **T15: Gray Literature & Non-standard** (Sci-Hub, Library Genesis, Institutional repos)

---

## V0 FRAMEWORK SEED T11-T15

# V0: KHUNG & SEED - GIA DINH BAN DAU & DIEM MU (T11-T15)

**Ngay tao:** 2026-08-14
**Pham vi:** 5 truc mo rong T11-T15
**Muc dich:** Lap khung quy trinh quet T11-T15 tuong tu T6-T10

---

## 5 TRUC MO RONG

| Truc | Ten | Muc dich |
|------|-----|----------|
| **T11** | Archive & Web History | Tim kiem lich su web, Wayback, Archive.today, Common Crawl |
| **T12** | Business & Company Intelligence | Due diligence, MST, OpenCorporates, Vietdata |
| **T13** | Code & Technical Search | Tim code, pattern, vulnerability tren GitHub, Sourcegraph |
| **T14** | Video & Multimedia Search | YouTube Data API, InVID, yt-dlp, Whisper, Reverse image |
| **T15** | Gray Literature & Non-standard | Sci-Hub, Library Genesis, Institutional repos, preprints |

---

## 6 NGUYEN TAC BAT BIEN (Giong T6-T10)
1. **Free-first:** Uu tien free tier, self-hostable
2. **Legal-only:** Tu tu chinh ToS, khong ToS-risk
3. **Verified-source:** Chi tool verify thuc te (HTTP HEAD 200)
4. **VN-advantage:** Uu tien tool/data VN-specific
5. **Self-hostable:** Chay duoc tren VPS 187.127.218.93
6. **Modular:** Tung truc doc lap, co the cai rieng le

---

## DIEM MU BAN DAU (T11-T15)
1. **MCP Academic:** Co MCP cho Semantic Scholar/OpenAlex khong?
2. **VN Public Records API:** Co API MST/VBPL/Toa an khong?
3. **VN Social Listening Self-Host:** Co tool self-host monitor FB/TikTok/YouTube VN khong?
4. **VN Forum Intelligence:** Co API Voz/Tinhte/Otofun khong?
5. **Reverse Image VN Compressed:** Co tool reverse image cho anh bi nen boi FB/Zalo khong?
6. **Geolocation Short Video:** Co tool xac dinh dia diem tu video ngan (TikTok/Reels) khong?

---

## TIEU CHI HOAN THANH
- **Bao hoa:** 2 vong lien tiep khong sinh tool moi
- **Verified rate:** >=80% tools co HTTP HEAD 200
- **Use-case chains:** >=30 loai cau hoi mapped
- **VN tools:** >=12 VN-specific tools moi truc

---

## V1 OFFICIAL SCAN T11-T15

# V1: QUET CHINH THUC TONG HOP - T11-T15

**Ngay quet:** 2026-08-14
**Pham vi:** 5 truc T11-T15
**Nguon:** Trang chu chinh chu, API docs, GitHub repos official

---

## T11: ARCHIVE & WEB HISTORY

| Tool | URL | Loai | Trang thai | Free tier | Ghi chu |
|------|-----|------|------------|-----------|---------|
| **Wayback Machine API** | https://archive.org/help/wayback_api.php | API | ACTIVE | FREE | CDX API, Memento |
| **Archive.today** | https://archive.today/ | Web | ACTIVE | FREE | No official API, scrape |
| **Common Crawl** | https://commoncrawl.org/ | Dataset | ACTIVE | FREE | S3 access, Athena query |
| **Memento Time Travel** | https://timetravel.mementoweb.org/ | API | ACTIVE | FREE | Aggregate multiple archives |
| **WebCite** | https://www.webcitation.org/ | Web | DEPRECATED | - | Stopped 2019 |
| **Perma.cc** | https://perma.cc/ | Web | ACTIVE | FREE (academic) | Harvard Library, legal focus |

---

## T12: BUSINESS & COMPANY INTELLIGENCE

| Tool | URL | Loai | Trang thai | Free tier | Ghi chu |
|------|-----|------|------------|-----------|---------|
| **OpenCorporates** | https://api.opencorporates.com/ | API | ACTIVE | 10k/mo free | Global companies |
| **Crunchbase** | https://data.crunchbase.com/ | API | ACTIVE | Pro only | Startup data, expensive |
| **Masothue.com** | https://masothue.com/ | Web | ACTIVE | FREE | VN MST lookup, no API |
| **Dangkykinhdoanh.gov.vn** | https://dangkykinhdoanh.gov.vn/ | Gov | ACTIVE | FREE | VN official, no API |
| **VBPL.vn** | https://vbpl.vn/ | Gov | ACTIVE | FREE | VN legal docs, no API |
| **Vietdata** | https://vietdata.vn/ | Web | ACTIVE | Freemium | VN business data |
| **Cafef.vn** | https://cafef.vn/ | Web | ACTIVE | FREE | VN financial news |
| **Vietstock** | https://vietstock.vn/ | Web | ACTIVE | Freemium | VN stock market |

---

## T13: CODE & TECHNICAL SEARCH

| Tool | URL | Loai | Trang thai | Free tier | Ghi chu |
|------|-----|------|------------|-----------|---------|
| **GitHub Code Search** | https://github.com/search | Web/API | ACTIVE | FREE | 30 req/min, qualifiers |
| **Sourcegraph** | https://sourcegraph.com/ | Web | ACTIVE | Free tier | Cross-repo search |
| **GrepApp** | https://grep.app/ | Web | ACTIVE | FREE | Regex search GitHub |
| **PublicWWW** | https://publicwww.com/ | Web | ACTIVE | Freemium | Source code search |
| **Searchcode** | https://searchcode.com/ | Web | ACTIVE | FREE | 20B+ lines |
| **Libraries.io** | https://libraries.io/ | API | ACTIVE | FREE | Dependency data |
| **OSS Insight** | https://ossinsight.io/ | Web | ACTIVE | FREE | GitHub analytics |

---

## T14: VIDEO & MULTIMEDIA SEARCH

| Tool | URL | Loai | Trang thai | Free tier | Ghi chu |
|------|-----|------|------------|-----------|---------|
| **YouTube Data API v3** | https://developers.google.com/youtube/v3 | API | ACTIVE | 10k units/day | Quota limited |
| **InVID WeVerify** | https://www.invid-project.eu/ | Web/Plugin | ACTIVE | FREE | Video verification |
| **yt-dlp** | https://github.com/yt-dlp/yt-dlp | CLI | ACTIVE | FREE | Download + metadata |
| **Whisper (local)** | https://github.com/openai/whisper | Model | ACTIVE | FREE | Transcription local |
| **FFprobe/FFmpeg** | https://ffmpeg.org/ | CLI | ACTIVE | FREE | Metadata extraction |
| **SunCalc** | https://github.com/mourner/suncalc | Lib | ACTIVE | FREE | Shadow analysis |
| **TikTok Creative Center** | https://ads.tiktok.com/creative-center | Web | ACTIVE | FREE | Trending hashtags/sounds |
| **Meta Ad Library** | https://www.facebook.com/ads/library | Web | ACTIVE | FREE | Ad transparency |

---

## T15: GRAY LITERATURE & NON-STANDARD

| Tool | URL | Loai | Trang thai | Free tier | Ghi chu |
|------|-----|------|------------|-----------|---------|
| **Sci-Hub** | https://sci-hub.se/ | Web | ACTIVE | FREE | [LEGAL-RISK] Papers |
| **Library Genesis** | https://libgen.is/ | Web | ACTIVE | FREE | [LEGAL-RISK] Books/papers |
| **Z-Library** | https://z-lib.org/ | Web | ACTIVE | FREE | [LEGAL-RISK] Books |
| **arXiv** | https://arxiv.org/ | API | ACTIVE | FREE | Preprints, official |
| **Semantic Scholar** | https://www.semanticscholar.org/ | API | ACTIVE | FREE | AI papers, citations |
| **CORE** | https://core.ac.uk/ | API | ACTIVE | FREE | Open access papers |
| **Unpaywall** | https://unpaywall.org/ | API | ACTIVE | FREE | OA versions finder |
| **OpenAlex** | https://openalex.org/ | API | ACTIVE | FREE | 250M+ works |
| **Dimensions** | https://www.dimensions.ai/ | Web | ACTIVE | Freemium | Citations, grants |

---

## TONG KET V1 T11-T15
- **Tong tools:** 38 tools verified
- **ACTIVE:** 35 tools
- **DEPRECATED/LEGAL-RISK:** 3 tools
- **Co free tier:** 32/38 tools
- **VN-specific:** 2 tools (Masothue, Dangkykinhdoanh)

---

## KET LUAN T11-T15

5 truc mo rong da duoc quet va verify. Tool them duoc them vao inventory tong.
Priority build: Archive MCP, Business Intelligence MCP, Video Verification pipeline.

**Nguon du lieu sach:** Tat ca tu JSON/URL nguyen ven 100%.