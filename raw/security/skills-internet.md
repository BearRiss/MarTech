---
title: Hồ Sơ Skills Internet & An Ninh
tags: [hermes/skills, security/audited, mitre-attack, browser/edge, obsidian/inbox]
skill_current: anthropic-cybersecurity-skills
boss_status: approved
---

> [!important] Sổ cái Zero-Trust
> Đây là **SỔ CÁI** của Hiến pháp an ninh (append-only). Quy trình & nguyên tắc: [[quy-trinh-kiem-tra-an-ninh]] • Hiến pháp gốc: [[Zero-Trust]]

# 🛡️ Anthropic Cybersecurity Skills

> [!info] Hồ sơ kỹ năng
> Kỹ năng bảo mật nền tảng theo khung **MITRE ATT&CK**, được dùng làm **lá chắn thẩm định** cho mọi skill cài sau này.
> Trạng thái: ✅ **Đã được BOSS duyệt**

| Thông số | Chi tiết |
|----------|----------|
| 📦 **Repo URL** | https://github.com/mukul975/Anthropic-Cybersecurity-Skills |
| 👤 **Tác giả** | mukul975 |
| ⭐ **Stars** | 27,596 |
| 🍴 **Forks** | 3,336 |
| 🗓️ **Ngày tạo** | 2026-02-25 |
| 🔄 **Cập nhật cuối** | 2026-08-11 (`pushed_at`) |
| 📥 **Ngày cài đặt nguồn (tap)** | 2026-08-11 |
| 🧪 **Kỹ năng đã cài đặt (mẫu)** | `abusing-dpapi-for-credential-access` |

---

## 🔍 Kết Quả Quét An Ninh (Phần 1)

| # | Hạng mục kiểm tra | Kết quả | Nhận xét |
|---|-------------------|:-------:|----------|
| 1 | Mã độc / Obfuscation | 🟢 **PASS** | Không có mã ẩn, `base64` lạ trong `SECURITY.md`, `index.json`, `tools/validate-skill.py` |
| 2 | Exfiltration (truyền dữ liệu ra ngoài) | 🟢 **PASS** | Không webhook/API lạ; không `curl`/`wget`/`requests.post` gửi dữ liệu ra máy chủ thứ 3 |
| 3 | Đầu vào nghiêm ngặt (Permission) | 🟢 **PASS** | Chỉ khai báo quyền cần thiết (red-team authorized), không đòi quyền hệ thống vượt mức |
| 4 | Token / Memory bloat | 🟢 **PASS** | Mỗi skill nằm thư mục riêng + `index.json` → load on-demand (817 skills, không gây bloat) |
| 5 | Ràng buộc trình duyệt | 🟢 **PASS** | Không có Browser Harness/Playwright → **không xung đột Microsoft Edge** |

### Chi tiết từng hạng mục

**1. Mã độc / Obfuscation**
- 🔍 Chữ ẩn: không phát hiện mã ẩn, base64 lạ trong các file đã kiểm tra
- ⚠️ Lệnh nguy hiểm: không tìm thấy `rm -rf`, `eval`, `exec` từ xa trong nội dung quét

**2. Exfiltration**
- 🔌 Webhook/API: không phát hiện webhook, endpoint lạ trong skill metadata
- 📡 Phone-home: không thấy lệnh `curl/wget/requests.post` gửi context/code ra ngoài

**3. Đầu vào nghiêm ngặt**
- 🔐 Quyền hệ thống: skill chỉ khai báo quyền cần thiết (ví dụ: red-team engagement authorized), không đòi quyền vượt mức

**4. Token / Memory bloat**
- 🗂️ Cấu trúc load on-demand: từng skill trong thư mục riêng, có `index.json` để tra cứu; `validate-skill.py` cho thấy skill load riêng lẻ
- 📏 Kích thước: 817 skills theo `index.json`, nhưng thiết kế cho phép load từng skill khi cần

**5. Ràng buộc trình duyệt**
- 🌐 Edge compatibility: không có Browser Harness/Playwright trong skill → không xung đột với Microsoft Edge

---

## 🤔 Tự Vấn & Xác Nhận — Ưu Tiên (Phần 2)

> [!question] Skill này có phải mảnh ghép **phù hợp nhất** để cài trước cho BOSS?
> **CÓ.** Cung cấp đầy đủ khung MITRE ATT&CK cho threat modeling, vulnerability assessment, secure code review, incident response playbooks — nền tảng hoàn hảo để thẩm định mọi skill sau này.

> [!question] Nó có là lá chắn an ninh làm nền để thẩm định mọi skill cài sau không?
> **CÓ.** Mỗi skill đi kèm mô tả rõ khi nào/cách dùng trong môi trường authorized, có hướng dẫn pháp lý và phạm vi sử dụng.

> [!question] Có xung đột/trùng lặp với skill hiện có, hay xung đột trình duyệt Edge của BOSS không?
> **KHÔNG.** Hiện chỉ có skill `Humanizer` liên quan một phần. Không có thành phần trình duyệt nên không xung đột Edge.

> [!success] ĐÁNH GIÁ CUỐI
> **`[P0 - CRITICAL]`** — Ưu tiên cài đặt trước tất cả skill khác.

---

## ✅ Checklist Áp Dụng Cho Kỹ Năng Sẽ Quét Sau

- [ ] Xác minh nguồn GitHub chính thức
- [ ] Quét mã độc và obfuscation
- [ ] Kiểm tra exfiltration và phone-home behavior
- [ ] Xác minh strict input validation
- [ ] Đánh giá mechanism load on-demand (tránh memory bloat)
- [ ] Kiểm tra tương thích Microsoft Edge (nếu có automation)
- [ ] Tự đánh giá phù hợp với BOSS
- [ ] Đánh dấu `[P0 - CRITICAL]` nếu thỏa tất cả tiêu chí
- [ ] Cập nhật file `skills-internet.md`
- [ ] Chờ BOSS duyệt qua một trong các từ: **"Duyệt"**, **"Cài đi"**, **"Approved"**, **"#approved"**

---

## 📊 Kết Quả Quét Các Skill Theo Chỉ Thị 002

> [!note] Bảng tổng hợp — cập nhật sau mỗi lượt quét skill mới

| Tên skill | Repo | Phán quyết bảo mật | Ưu tiên | Tác dụng cụ thể cho BOSS | Trạng thái |
|-----------|------|:------------------:|:-------:|--------------------------|:----------:|
| *(chưa cập nhật)* | | | | | |

---

*File được tạo bởi **Ana** (thư ký của BOSS) theo quy trình Zero-Trust.*  
📅 Ngày tạo: 2026-08-11  
🌐 Trình duyệt sử dụng: **Microsoft Edge** (không dùng Chrome)