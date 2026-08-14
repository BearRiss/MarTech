# MANIFEST — DEEP-RESEARCH RAW DATA INGEST 2026-08-14

> **C��NH BÁO C��NG:** Nội dung thư mục này do LLM sinh ra. **Không đủ tư cách làm SRC- cho §31**. Mọi claim rút ra phải truy về URL gốc và verify độc lập.

---

## Thông tin đ��t nạp
- **Ngày nạp:** 2026-08-14
- **Nguồn gốc:** Kho khảo sát T1-T17 tại `~/.hermes/skills/SEARCH_INFRASTRUCTURE_AUDIT/`
- **Phạm vi:** 17 trục (T01-T17) — chỉ dữ liệu sạch (JSON, URL, OUTPUT_1, OUTPUT_2)
- **Loại bỏ:** 43/100 file survey hỏng encoding (chữ Việt 3-byte → U+FFFD)
- **Hạng nguồn:** `agent-output` (mô hình sinh) — **không phải `articles` (người viết)**

---

## Danh sách file + SHA256 + Phạm vi trục

|| File | SHA256 | Kích thước | Trục | Ghi chú ||
||------|--------|------------|------|---------|
|| OUTPUT_1_INVENTORY.md | 9fff2275a4b72d72c902d47cb2fb678ab9e344bcd3b3f3dbfc5420bb8dfa0d14 | 13539 bytes | T01-T17 (inventory) | JSON/MD sạch |
|| OUTPUT_2_CAPABILITY_MATRIX.md | d5854017c4ae532676dde81b5f551a30f91ac167e95e13aa4901e403d2e7d1c8 | 12670 bytes | T01-T17 (matrix) | JSON/MD sạch |
|| V1_T10_MEDIA_RAW.json | a49371dc3f408ae793bf8f386dfa95e24c6593f8916752f9b3ebd65d25ebf50c | 143433 bytes | T10 | JSON/MD sạch |
|| V1_T11_ARCHIVE_RAW.json | 576274a4a9eb8a553ba57a25af7dbe9b4e3599ca70653ab9cc5183bb1b5fb128 | 62244 bytes | T11 | JSON/MD sạch |
|| V1_T12_BUSINESS_RAW.json | 3f3020679e810167e1c5c4a763657d208c1c458cc56e67ba558ae5da0b861e5a | 68511 bytes | T12 | JSON/MD sạch |
|| V1_T13_CODE_RAW.json | 084d9fe9bf61acd4e1a0290d24c769ae06c7d426d7e65ec48c9b782f1053d64f | 69703 bytes | T13 | JSON/MD sạch |
|| V1_T14_VIDEO_RAW.json | 37cf2d4453fe55ad2bbbb5c8453a57a97dd74fb279710e6b77fb8ed7ac9c0db7 | 124514 bytes | T14 | JSON/MD sạch |
|| V1_T15_GRAY_RAW.json | 51a31a01cf75d5454ed968b23358c6700e2b112dd04adfce913353e15aa645c2 | 130614 bytes | T15 | JSON/MD sạch (có U+FFFD) |
|| V1_T6_MCP_REGISTRY_RAW.json | 8ff22364fd31f609b91d795cc0646729831da2518b4e58594d8d6ab09cd5c9cc | 20460 bytes | T6 | JSON/MD sạch |
|| V1_T7_ACADEMIC_RAW.json | b9252c97dbb82daa16c904590a9425df92e5ef99ae5110e6958025f557a91450 | 74290 bytes | T7 | JSON/MD sạch |
|| V1_T8_SOCIAL_RAW.json | 093a0708eaa13a47b25f28b691fe6bddfbf6b5065446e4a7ff36680927f025c0 | 115896 bytes | T8 | JSON/MD sạch |
|| V1_T9_IDENTITY_RAW.json | ea72cb9e6318edf0046114889dc0851ee89a8428db00298db59dc711a06df316 | 100574 bytes | T9 | JSON/MD sạch |
|| V2_awesome_forensics.md | 20bdb06857befe350efcab5b9ba51171186629144360fda42c7b6d5662d3e72e | 24560 bytes | T06,T08,T11-T15 | JSON/MD sạch |
|| V2_awesome_geospatial.md | 6c6f17f6523d911e4c657695ec861519f0ef6c96db68ca78c8f43a9ab4e38454 | 231291 bytes | T06,T08,T11-T15 | JSON/MD sạch |
|| V2_AWESOME_LISTS_T11_T15.json | bc8b5ed98f970162896079b28ffc7a385609e467e27b98be92ce5969c9e80bd8 | 158495 bytes | T11-T15 | JSON/MD sạch |
|| V2_AWESOME_LISTS_T11_T15_v2.json | 521a5845e5334fea27dabeaff892c2043ad4bb7364e4a621a21f61fc40ed7707 | 411768 bytes | T11-T15 | JSON/MD sạch |
|| V2_awesome_osint.md | 6bf3c4c01e0803446708a6d5ee33d232109975248e50195734302a6674bb8cdc | 149097 bytes | T06,T08,T11-T15 | JSON/MD sạch |
|| V2_awesome_osint_alt.md | 2805ad68bad71da14ae4bbbd73ba0da5cfafeabb18c4a29592a8ed8dfc9560bd | 92593 bytes | T06,T08,T11-T15 | JSON/MD sạch |
|| V2_AWESOME_RELEVANT.json | e62b10d4fd8f1622a8739ff29baa3165516c5afa123960f420776492c3997451 | 31985 bytes | T11-T15 | JSON/MD sạch |
|| V2_awesome_threat_intel.md | a07672e6a7d305a926d6f70a7dde5c9909abb0bb7cf0ed1d7e5a6aa437073d15 | 91494 bytes | T06,T08,T11-T15 | JSON/MD sạch |
|| V2_AWESOME_TOOLS.json | fa333aec9c39305302f7addefd58e2bc7a4a62e36c1c952fdb79710d1694f2ca | 58596 bytes | T11-T15 | JSON/MD sạch |
|| V2_COMMUNITY_RAW.json | 7a2a6339dc81cbbdddbd9d0d8926d719163496e6ae48cffe397f79d0620d3486 | 55377 bytes | T01-T17 | JSON/MD sạch |
|| V2_T11_TOOLS.json | 7fd83887485959f72cce351f0969110f3e31a9da8782ab9214af66caf054e2e1 | 5263 bytes | T11 | JSON/MD sạch |
|| V2_T12_TOOLS.json | 033fb1b932e4b8c31adf46f0d58cdf3d6327b1ed2c31916e887873aae26004da | 43972 bytes | T12 | JSON/MD sạch |
|| V2_T13_TOOLS.json | 2d3dc617c2c4c33d3914bec72deffb1e708c46ed9682c59950b1844b3a5db182 | 38795 bytes | T13 | JSON/MD sạch |
|| V2_T14_TOOLS.json | c379bc51c518203ff2ea73cd9ae903ee962bb165b80498b671d5e08ff45b3f4c | 17252 bytes | T14 | JSON/MD sạch |
|| V2_T15_TOOLS.json | 551d4ad5568c3bfada8ed266783dbb8e2eed67b97e9f2cded43d0acba23dcfa0 | 63567 bytes | T15 | JSON/MD sạch |
|| V5_ALL_URLS_TO_VERIFY.json | ae8a5b6d4191b53f5af0bfebf8ec0d662a91f5206c8ddf2e036a3735ac67c127 | 52399 bytes | T01-T17 | JSON/MD sạch |
|| V5_VERIFICATION_RESULTS.json | 9e653700feb51a32240bf2726f0b95c604f0d31884b6f9e40549694176361d45 | 26748 bytes | T01-T17 | JSON/MD sạch |
|| V5_VERIFICATION_RESULTS_T11_T15.json | aedb05d7828a134e16101349c36f4b0bc09d710c9dc806c974c0e2d0798c9dab | 25817 bytes | T01-T17 | JSON/MD sạch |
|| FINAL_REPORT.md | (regen-2026-08-14) | 38268 bytes | T01-T17 (report) | REGEN từ JSON/MD sạch |
|| FINAL_REPORT_T11_T15.md | (regen-2026-08-14) | 7639 bytes | T11-T15 (report) | REGEN từ JSON/MD sạch |
|| FINAL_REPORT_METHODOLOGY_T16_T17.md | (regen-2026-08-14) | 7384 bytes | T16-T17 (report) | REGEN từ JSON/MD sạch |
|| V4_GAP_ANALYSIS.md | (regen-2026-08-14) | 1743 bytes | T01-T17 (gap) | REGEN từ JSON/MD sạch |
|| V4_GAP_ANALYSIS_T11_T15.md | (regen-2026-08-14) | 838 bytes | T11-T15 (gap) | REGEN từ JSON/MD sạch |
|| V4_GAP_ANALYSIS_METHODOLOGY_T16_T17.md | (regen-2026-08-14) | 1153 bytes | T16-T17 (gap) | REGEN từ JSON/MD sạch |
|| V6_SKILL_SYNTHESIS.md | (regen-2026-08-14) | 1798 bytes | T01-T17 (skill) | REGEN từ JSON/MD sạch |
|| V6_SKILL_SYNTHESIS_T11_T15.md | (regen-2026-08-14) | 804 bytes | T11-T15 (skill) | REGEN từ JSON/MD sạch |
|| V6_SKILL_SYNTHESIS_METHODOLOGY_T16_T17.md | (regen-2026-08-14) | 946 bytes | T16-T17 (skill) | REGEN từ JSON/MD sạch |
|| V0_FRAMEWORK_SEED_T11_T15.md | (regen-2026-08-14) | 1851 bytes | T11-T15 (seed) | REGEN từ JSON/MD sạch |
|| V1_OFFICIAL_SCAN_T11_T15.md | (regen-2026-08-14) | 4727 bytes | T11-T15 (scan) | REGEN từ JSON/MD sạch |
|| V1_OFFICIAL_METHODOLOGY_T16_T17.md | (regen-2026-08-14) | 2700 bytes | T16-T17 (method) | REGEN từ JSON/MD sạch |
|| V2_COMMUNITY_METHODOLOGY_T16_T17.md | (regen-2026-08-14) | 2751 bytes | T16-T17 (method) | REGEN từ JSON/MD sạch |

## Thư mục OUTPUTS/
(chứa OUTPUT_1_INVENTORY.md, OUTPUT_2_CAPABILITY_MATRIX.md, OUTPUT_3_RECIPES.md, OUTPUT_4_SKILLS.md, OUTPUT_5_APPENDICES.md từ các đ��t trước)
