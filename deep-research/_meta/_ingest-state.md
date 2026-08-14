# INGEST STATE — DEEP-RESEARCH

## Thông tin đ��t nạp
- **Ngày:** 2026-08-14
- **Nguồn:** Dữ liệu sạch từ khảo sát T1-T17 (OUTPUT_1_INVENTORY.md, OUTPUT_2_CAPABILITY_MATRIX.md, V1_T*_TOOLS.json, V2_awesome_*.md)
- **Vault:** D:\Ai for Future\MarTech (đã có MarTech sẵn)
- **Cấu trúc:** deep-research/{skills,concepts,playbooks,tools,maps,dashboards,_templates,_meta}
- **Raw destination:** raw/agent-output/deep-research/2026-08-14/

## Git state
- **Checkpoint commit:** b50fd7a (chore: add 4 new files before deep-research ingest)
- **Tag rollback:** pre-dr-ingest-2026-08-14
- **Backup:** D:\Ai for Future\MarTech-backup-2026-08-14

## Tiến độ GĐ
- [x] GĐ0.5 — Git checkpoint + tag + backup
- [x] GĐ1 — Tạo khung thư mục + 4 template + _schema.md + _tu-vung.md
- [x] GĐ2 — Copy raw sạch + _manifest.md (33 file, SHA256 verified)
- [ ] GĐ3 — Sinh concepts (prefix dr-)
- [ ] GĐ4 — Sinh tool notes (prefix dr-, evidence_tier: inventory)
- [ ] GĐ5 — Sinh playbooks (whitelist API free)
- [ ] GĐ6 — Maps T01-T17 + dashboards (Dataview + .base + snapshot)
- [ ] GĐ7 — Kiểm tra toàn vẹn đồ thị
- [ ] GĐ9 — Render PDF (Edge headless)
- [ ] GĐ10 — Quét key + commit kết quả

## Thống kê thực tế
- Raw files copied: 33 files (JSON + MD clean)
- Concepts: ~25-30
- Tools: ~155 (từ OUTPUT_1) + ~1015 thô (từ V1_T*_TOOLS.json) → dedup ~200-250 unique
- Playbooks: ≥15
- Skills: 6-10
- Maps: 18 (00-ban-do-tong + T01-T17)
- Dashboards: ≥8

## Lưu ý quan trọng
- 43/100 file survey hỏng encoding (chữ Việt 3-byte) — KH��NG nạp
- Chỉ nạp dữ liệu sạch: JSON, URL, OUTPUT_1, OUTPUT_2
- Văn xuôi tiếng Việt sẽ sinh lại sau khi fix agent encoding