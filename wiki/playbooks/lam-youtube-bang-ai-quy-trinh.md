---
type: playbook
tags: [martech, content, video, youtube, ai, automation]
created: 2026-08-12
updated: 2026-08-12
sources: [wiki/sources/lam-youtube-bang-ai-2026-full-quy-trinh.md]
verified:
---

# Playbook: Làm YouTube Bằng AI 2026 (5 bước)

> **Trạng thái:** DRAFT — tổng hợp từ video 4 giờ của Thanh Hai - Learn AI (2026-07-25), chờ BOSS review.
> Mục tiêu: quy trình tái sử dụng để sản xuất video YouTube bằng AI từ A–Z.

## 1. Tìm key & nghiên cứu thị trường (bước quan trọng nhất — ~50% thành công)

**Tư duy cốt lõi:** Tìm "content win" (tiêu đề/thumbnail/format đã được chứng minh view) rồi **đổi ngách / đổi góc nhìn / đổi format** — KHÔNG copy trực tiếp.

- **Ngách** = chủ đề con trong một chủ đề lớn (vd: chủ đề "du lịch" → ngách "du lịch Tây Nguyên"; chủ đề "tài chính" → ngách "sở hữu tài sản"). Mỗi ngách = một tệp người xem khác nhau.
- **Công thức:** Content win cũ + Format đang hot (vd video VEO/AI) + Góc nhìn mới = **ngách mới**.
- **Chọn ngách RPM cao:** tài chính, sức khỏe, giáo dục, hướng dẫn — nhắm người 40+ (người có tiền để quảng cáo trả).
- **Quy trình tìm:** tạo kênh nghiên cứu riêng → lọc video 3–20 phút mới trong năm → tìm kênh nhỏ-view-to chưa bão hòa → dùng AI phân tích kịch bản/thuật toán → đổi ngách.
- **5 tiêu chí chốt key:** (1) phù hợp thời gian làm, (2) phù hợp tài chính (đầu tư ít), (3) duy trì được 15–30 video, (4) thích/hiểu nó, (5) phù hợp kiến thức & chính sách YouTube thời điểm đó.

## 2. Setup kênh YouTube

- Mỗi **kênh = 1 profile riêng**; một mail nên dùng 1 kênh (tránh bị "đai lây" khi 1 kênh gặp sự cố).
- Tạo logo/banner bằng AI (vd prompt "logo Samurai nền trắng").
- **Tối ưu toàn bộ cài đặt:** tên, mô tả, từ khóa kênh (6 sale-key), quốc gia, ngôn ngữ, verify số điện thoại, yêu cầu "không dành cho trẻ em", bật kiếm tiền, thêm link liên kết.

## 3. Viết content bằng AI

- **Phân tích đối thủ bằng AI** (Claude/Claude-like): dán nội dung kịch bản + insight comment → AI rút **cấu trúc win**.
- **Tạo prompt viết kịch bản** dùng được trên mọi AI (Gemini/ChatGPT): khóa bằng cấu trúc đối thủ, phù hợp chính sách YouTube, thông tin kiểm chứng.
- **Viết tiếng Việt trước** → đọc lại kiểm tra → **dịch sang tiếng Anh** (để text-to-speech chuẩn).
- **Tạo nhân vật cố định** (vd Samurai) để kênh có bản sắc riêng, khác biệt.
- Tự tạo prompt riêng cho kênh của mình (không nên xin prompt của người khác — tránh content trùng).

## 4. Chuẩn bị voice + SRT + ảnh

- **Voice:** ElevenLabs (hoặc Vbee giọng Việt) — chọn giọng tiếng Anh trung niên/nam, tạo giọng từ script.
- **SRT:** kéo audio vào CapCut → auto-subtitle → export SRT.
- **Làm gọn SRT bằng AI:** prompt "chuyên gia chỉnh sửa phụ đề" gom câu đủ ý, 5–10 giây/block, giữ timeline.
- **1 block SRT = 1 ảnh/prompt:** tạo prompt ảnh cho từng block SRT (giữ nhân vật cố định) → tạo ảnh bằng AI (VEO/Flash/Google) → **edit chỉ cần kéo ảnh khớp SRT** = edit nhanh, không lệch.

## 5. Edit, thumbnail, đăng video & tối ưu SEO

- **Edit trong CapCut:** kéo ảnh theo thứ tự khớp SRT, thêm hiệu ứng lắc nhẹ/zoom, phông chữ, copy-paste thuộc tính ảnh.
- **Xuất:** 1080p, bitrate nâng cao (20.000 VBR), tỷ lệ theo nền tảng.
- **Thumbnail bằng AI:** dựa trên nhân vật + kịch bản + style đối thủ → tạo ảnh thu hút (lưu ý: AI không tạo được nhân vật anime có bản quyền như Naruto/Luffy).
- **Đăng video tối ưu SEO:**
  - Tiêu đề win + mô tả **có mốc thời gian (timeline)** — giúp khán giả & AI dễ hiểu nội dung.
  - Gắn **playlist**, **thumbnail**, **phụ đề (SRT)**, **tags** (5 sale-key), **logo M**.
  - Khai báo "có sử dụng AI" + "không dành cho trẻ em".
  - **Lên lịch khung giờ** (test 5h sáng / 9–10h tối theo khán giả).
  - Đăng đều đặn mỗi ngày 1 video đầu.

## Liên quan
- [[lam-youtube-bang-ai-2026-full-quy-trinh]] — nguồn đầy đủ
- [[graph-engineering]] — tối ưu workflow (nối: quy trình này có thể graph-hóa các bước độc lập)
- [[reasoning-plumbing-verification]] — tách việc AI vs. code