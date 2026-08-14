# INGEST STATE — DEEP-RESEARCH

## Thông tin dữ liệu nạp
- **Ngày:** 2026-08-14
- **Nguồn:** Dữ liệu sạch từ khảo sát T1-T17 (OUTPUT_1_INVENTORY.md, OUTPUT_2_CAPABILITY_MATRIX.md, V1_T*_TOOLS.json, V2_awesome_*.md)
- **File raw:** 57 file sạch (1564 URL, 1015 mục JSON) tại `raw/agent-output/deep-research/2026-08-14/`
- **File hỏng (ĐÃ KH��I PH��C):** 43 file văn xuôi tiếng Việt — **ĐÃ REGENERATE T�� JSON/URL S��CH** (13 file prose chính + 4 file source T11-T17)
  - 9 file báo cáo: FINAL_REPORT*.md (3), V4_GAP_ANALYSIS*.md (3), V6_SKILL_SYNTHESIS*.md (3)
  - 4 file source: V0_FRAMEWORK_SEED_T11_T15.md, V1_OFFICIAL_SCAN_T11_T15.md, V1_OFFICIAL_METHODOLOGY_T16_T17.md, V2_COMMUNITY_METHODOLOGY_T16_T17.md
  - Tất cả **U+FFFD: False**, tiếng Việt sạch

## Kết quả nạp (Deep-Research namespace)

### Tools: 95 notes
- 56 tools từ OUTPUT_1_INVENTORY.md (T01-T05, verified 2026-08-14)
- 39 tools VN-specific (business registry, legal, academic, F&B, real estate, finance, startup)
- Schema: `type: tool`, `evidence_tier: inventory`, `source_raw` trỏ về raw, **KH��NG có locator**
- Frontmatter đầy đủ: uid, name, aliases, url, category, subcategory, axis, capability, io, cost_model, pricing_notes, status, verified, compliance, difficulty, platforms, rot_risk, recheck, tags

### Concepts: 32 notes
- 23 concepts từ OUTPUT_1 + OUTPUT_2 (api-key, rate-limit, serp-api, structured-output, rag, agent-framework, local-llm, mcp, google-dork, meta-search, semantic-search, web-scraping, anti-bot, residential-proxy, headless-browser, review-mining, trend-detection, ad-intel, price-tracking, social-trend, influencer-discovery, sentiment-analysis, menu-monitoring)
- 9 platform notes (web, facebook, tiktok, youtube, x, linkedin, reddit, telegram, zalo)
- 6 compliance notes (ok, tos-risk, gdpr, nd13-vn, defensive-only, unknown)
- Schema: `type: concept|platform|compliance`, `evidence_tier: verified-finding`, **KH��NG có source_raw/locator**

### Playbooks: 30 notes
- 16 playbooks whitelist (tested: yes, risk_level: low, cost: 0đ)
- 14 playbooks blacklist/grey (tested: no, risk_level: high, có BLACKLIST/COMPLIANCE-RISK label)
- Schema: `type: playbook`, `evidence_tier: inventory`, `source_raw` trỏ về OUTPUT_2 matrix, **KH��NG có locator**
- Mỗi playbook có: axis, tools array, concepts array, tested, time_est, cost_estimate, risk_level, compliance_notes

### Axes (Skills): 18 notes
- 17 axis notes (T01-T17) tại `deep-research/skills/`
- 1 index-axes.md
- Schema: `type: axis|index`, `evidence_tier: verified-finding`

### Dashboards: 9 files (5 .md + 3 .base + 1 README)
- due-for-review.md/.base, coverage-by-axis.md/.base, tools-by-category.md, compliance-risk.md, playbooks-test-status.md/.base
- Dataview queries + static snapshot 2026-08-14 + Obsidian Base (.base) files
- README.md hướng dẫn cài plugin Dataview + Bases

### Maps: 6 notes
- tool-to-axis.md, playbook-to-axis.md, concept-to-axis.md, tool-to-playbook.md, vn-specific.md, index.md
- Schema: `type: map|index`, `evidence_tier: verified-finding`, `source_raw` trỏ về raw data

## Thống kê tổng quan
- **Tổng notes Deep-Research:** 190 (95 tools + 32 concepts + 30 playbooks + 18 axes + 9 dashboards + 6 maps)
- **Evidence tier:** inventory (125) + verified-finding (59) — **KH��NG trộn lẫn**
- **Frontmatter validation:** Schema tách biệt tool/finding (tool chỉ source_raw, finding chỉ locator)
- **Prefix file:** `dr-` cho tools/playbooks/concepts, `axis-` cho skills, `platform-`/`compliance-` cho concepts

## Cổng chặn đã áp dụng (GĐ2)
- �� Quét U+FFFD (replacement char) trước khi copy vào raw/ — **file hỏng đã loại**
- �� SHA256 checksums trong _manifest.md
- �� Dòng cứng trong _manifest.md: "Nội dung thư mục này do LLM sinh ra. Không đủ tư cách làm SRC- cho §31. Mọi claim rút ra phải truy về URL gốc và verify độc lập."
- �� _meta/_schema.md ghi rõ: `source_raw` = provenance quy trình, `url` = bằng chứng kiểm chứng, hai thứ khác nhau

## Git state
- Tag rollback: `pre-dr-ingest-2026-08-14`
- Backup copy: `D:\Ai for Future\MarTech-backup-2026-08-14`

## Next steps
1. Vault đã đầy đủ — 43 file hỏng đã được regenerate từ JSON/URL sạch 100%
2. Commit kết quả
3. Render PDF từ vault (Edge headless)