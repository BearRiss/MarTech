# SCHEMA DEEP-RESEARCH VAULT

## Frontmatter bắt buộc theo loại note

### Tool (type: tool)
| Trường | Bắt buộc | Giá trị hợp lệ | Mô tả |
|--------|----------|----------------|-------|
| uid | �� | tool-<slug> | Khoá định danh, không đổi khi rename |
| type | �� | tool | Loại note |
| name | �� | string | Tên gốc công cụ |
| aliases | �� | string[] | Tên tiếng Việt, viết tắt |
| url | �� | URL | URL nguyên văn |
| url_norm | �� | string | URL đã chuẩn hoá (bỏ scheme, www, trailing /, query) |
| axis | �� | T01..T17 | Trục khảo sát |
| category | �� | vocab | Từ v��ng đóng (xem _tu-vung.md) |
| capability | �� | string | 1 câu: làm được gì mà tool khác KH��NG |
| input | �� | string | Đầu vào |
| output | �� | string | Đầu ra |
| status | �� | active\|deprecated\|shutdown\|paywalled\|unknown | Trạng thái |
| verified | �� | YYYY-MM-DD | Ngày kiểm chứng |
| cost_model | �� | free\|freemium\|paid\|enterprise\|unknown | Mô hình chi phí |
| cost_note | �� | string | Hạn mức free, giá, ngày check |
| compliance | �� | string[] | ok\|tos-risk\|gdpr\|nd13-vn\|needs-authorization\|defensive-only |
| difficulty | �� | 1..5 | Độ khó dùng |
| platforms | �� | string[] | facebook\|tiktok\|youtube\|x\|linkedin\|reddit\|telegram\|zalo\|web |
| rot_risk | �� | high\|medium\|low | Rủi ro link rot |
| recheck | �� | YYYY-MM-DD | Ngày rà soát lại |
| alternatives | | string[] | [[tool-slug]] |
| concepts | �� | string[] | [[concept-slug]] — B��T BU��C ≥1 |
| evidence_tier | �� | inventory \| verified-finding | **Phân biệt 2 hệ tri thức** |
| source_raw | �� | wikilink | `[[raw/agent-output/deep-research/2026-08-14/file#muc]]` |
| tags | | string[] | Trạng thái: dang-dung\|thu-nghiem\|chua-dung\|can-verify\|stub\|dat-tien\|mien-phi\|uu-tien-cao\|rui-ro-phap-ly\|da-chet |

**LU��T C��NG:** Tool note CH�� có `source_raw`, C��M có `locator`. Finding (theo §31 MarTech) mới có `locator`. Hai trường KH��NG được giao nhau.

### Playbook (type: playbook)
| Trường | Bắt buộc | Giá trị |
|--------|----------|---------|
| uid | �� | pb-<slug> |
| type | �� | playbook |
| name | �� | string |
| tools | �� | [[tool-...]][] |
| concepts | �� | [[concept-...]][] |
| tested | �� | yes\|no |
| tested_date | (nếu yes) | YYYY-MM-DD |
| time_est | | string |
| cost_est | | string |
| compliance | �� | string[] |
| evidence_tier | �� | inventory \| verified-finding |
| source_raw | �� | wikilink |

### Concept (type: concept)
| Trường | Bắt buộc | Giá trị |
|--------|----------|---------|
| uid | �� | concept-<slug> |
| type | �� | concept |
| name | �� | string |
| aliases | �� | string[] |
| evidence_tier | �� | verified-finding |
| source_raw | �� | wikilink |
| tags | | string[] |

### Skill (type: skill)
| Trường | Bắt buộc | Giá trị |
|--------|----------|---------|
| uid | �� | sk-<slug> |
| type | �� | skill |
| name | �� | string |
| trigger | �� | string |
| description | �� | string |
| inputs | | string[] |
| outputs | | string[] |
| depends_on | | string[] |
| evidence_tier | �� | inventory \| verified-finding |
| source_raw | �� | wikilink |
| tags | | string[] |

---

## Từ v��ng đóng (Category) — XEM _meta/_tu-vung.md
category ∈ {search-engine, search-api, scraper, research-agent, agent-framework, mcp-server, registry, academic-index, citation-tool, social-search, social-listening, identity-lookup, media-verification, geo-osint, archive, company-data, market-data, patent, legal, code-search, dataset, model-hub, media-transcript, greyweb, methodology}

---

## Evidence Tier — PHÂN BI��T 2 H�� TRI TH��C
| evidence_tier | Ý nghĩa | Locator | Source_raw | Ai duyệt |
|---------------|---------|---------|------------|----------|
| inventory | Tool inventory, con trỏ, so sánh niêm yết | C��M | �� B��T BU��C | Ana (verified date) |
| verified-finding | Luận điểm, có số liệu so sánh, cần bảo vệ | �� B��T BU��C (char-offset §31) | C��M | BOSS (gõ "Duyệt") |

**Phép thử ranh giới:**
- "Tavily là search API cho LLM, URL này, giá niêm yết này, kiểm chứng ngày này" → **con trỏ** → inventory
- "Tavily rẻ hơn Serper 40% ở mức 10k truy vấn/tháng" → **luận điểm** → verified-finding → chạy §31

---

## Quy tắc Upsert (GĐ8)
Thang khớp trùng (thử theo thứ tự, dừng ở bậc đầu tiên khớp):
1. `uid` trùng
2. `url` tuyệt đối trùng
3. `url_norm` trùng
4. Tên đã chuẩn hoá + cùng domain
5. **KH��NG T�� QUY��T** → `_meta/can-nguoi-quyet-{{ngày}}.md`

---

## Naming Convention
- File: ASCII, kebab-case, ≤50 ký tự, không dấu, prefix `dr-` (tool, concept, playbook, skill)
- Tên tiếng Việt → `aliases`
- UID: `tool-<slug>`, `concept-<slug>`, `pb-<slug>`, `sk-<slug>`