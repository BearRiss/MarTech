# Decision ledger

> Ghi lại quyết định nào được đưa ra, bởi ai, dựa trên bằng chứng gì.
> Research không có decision ledger sẽ quên lý do tại sao nó đổi hướng.
> Quy ước ID: `DEC-` + 4 chữ số, không tái sử dụng (§25).

---

## DEC-0001 — Bất biến canonical là cột sống độ tin cậy

- **Ngày:** 2026-08-14 · **Bởi:** BOSS duyệt kiến trúc, Ana thực thi
- **Quyết định:** mọi finding phải thoả `load_canonical(source_id)[start:end] == source_text`,
  offset tính trên text đã canonical-hoá (UTF-8, strip BOM, CRLF→LF), không phải byte thô.
- **Vì sao:** đây vừa là điều kiện để hệ thống bằng chứng trung thực, vừa là USP
  của knowledge pack — click ra đúng ký tự nguồn, tất định.
- **Hệ quả:** `.hermes.md` §31. Mọi consumer (kể cả UI sản phẩm) phải canonical-hoá
  y hệt trước khi cắt chuỗi, nếu không offset lệch trên mọi máy Windows.

## DEC-0002 — LLM đề xuất, CODE phán quyết

- **Ngày:** 2026-08-14 · **Bởi:** BOSS
- **Quyết định:** LLM chỉ được trả `{quote, observation}`; **tuyệt đối không** được
  trả locator/offset/số dòng. Code tự tính và tự phán quyết.
- **Vì sao:** để LLM tự khai vị trí là mở đường cho nó bịa cả bằng chứng lẫn địa chỉ
  của bằng chứng — đầu độc chính hệ thống dựng ra để đảm bảo chính xác.
- **Đánh đổi:** trích chậm hơn, tỉ lệ loại cao hơn. Chấp nhận: vault lấy độ tin,
  không lấy kích thước.

## DEC-0003 — `fuzzy_ratio` không được dùng làm bảo chứng ngữ nghĩa

- **Ngày:** 2026-08-14 · **Bởi:** Ana đề xuất, ghi vào §31.3
- **Bằng chứng:** đo thật — sửa 1 chữ trong quote 190 ký tự vẫn cho ratio `0.9886`,
  tức lọt vào nhóm "chỉ lệch whitespace". Đổi `90%`→`80%` hay nuốt chữ `không`
  đảo ngược hoàn toàn nghĩa mà ratio không phản ánh.
- **Quyết định:** thêm guard trực giao — lệch **số liệu** hoặc lệch **từ phủ định**
  ép review bắt buộc bất kể ratio. Và **chỉ `verified` mới auto-promote**.
- **Hệ quả:** `altered`/`ambiguous` luôn qua mắt người, ratio cao đến đâu cũng vậy.

## DEC-0004 — Quote phải là một đoạn liền mạch; FND-0004 bị tách

- **Ngày:** 2026-08-14 · **Bởi:** BOSS uỷ quyền trực tiếp trong chat
- **Bằng chứng:** FND-0004 nối hai mảnh cách nhau ~750 ký tự bằng `" ... "`.
  Cả hai mảnh đều có thật trong nguồn (@1613, @2368) — không phải bịa — nhưng
  quote nối không bao giờ có char-offset liền mạch, tức không truy vết được.
- **Quyết định:** cấm quote nối bằng `...` (§31.5). FND-0004 → `status: superseded`,
  thay bằng **FND-0017** và **FND-0018**, mỗi cái một đoạn liền mạch.
- **Không xoá** FND-0004 (§25: id không tái sử dụng) — giữ làm vết audit.
  `query_vault.py` và `resolve.py --check-all` đều bỏ qua record superseded.

## DEC-0005 — Chữa lành quote khi duyệt, thay vì nới lỏng bất biến

- **Ngày:** 2026-08-14 · **Bởi:** BOSS uỷ quyền
- **Bằng chứng:** 8/13 finding cũ lệch nguồn, nguyên nhân áp đảo là quote bị lược
  mất dấu `**bold**` của markdown.
- **Phương án bị loại:** cho engine bỏ qua `**` khi so khớp. → **Từ chối**: nới lỏng
  chuẩn so khớp là phá chính USP byte-exact.
- **Quyết định:** giữ bất biến nghiêm ngặt, khi duyệt thì `quote := source_text`,
  lưu `original_quote` để audit. Sau bước này mọi record thoả bất biến ở cấp quote.
- **Ngoại lệ phải soi tay:** FND-0005 (quote nuốt mất 2 mục trong danh sách 6 mục),
  FND-0006 (quote vốn là tóm tắt của người, không phải trích dẫn), FND-0012
  (span sót `**` mở đầu). Ba ca này chữa tay, không để máy tự heal.

## DEC-0006 — Gộp Clippings/ về raw/articles/

- **Ngày:** 2026-08-14 · **Bởi:** BOSS chọn phương án "di chuyển file"
- **Bằng chứng:** 12/24 nguồn khai path `raw/articles/` nhưng file nằm ở `Clippings/`
  → chỉ 12/24 nguồn dùng được. §18 vốn đã quy định Web Clipper đổ về `raw/articles/`.
- **Quyết định:** chuyển 12 file về `raw/articles/`. Không đè file nào; không có
  link nội bộ nào trỏ `Clippings/`. Kết quả 24/24 nguồn resolve được.
## DEC-0007 — Xoá 4 bản clip trùng, bỏ hẳn thư mục Clippings/

- **Ngày:** 2026-08-14 · **Bởi:** BOSS ("nếu trùng thì xoá")
- **Bằng chứng:** so từng ký tự sau khi canonical-hoá — **thân bài của cả 4 file
  trùng khớp tuyệt đối** với bản trong `raw/articles/` (9306 / 5969 / 6713 / 9549
  ký tự, khớp 100%). Khác biệt duy nhất nằm ở frontmatter: `created: 2026-08-13`
  (bản re-clip) so với `2026-08-12`, và SRC-0004 có URL sạch hơn ở bản Clippings.
- **Kiểm trước khi xoá:** URL sạch đó **đã có sẵn** trong `sources.jsonl`
  (`SRC-0004.url`), nên xoá không làm mất thông tin nào.
- **Quyết định:** xoá 4 file (1 file đã tracked → `git rm`, 3 untracked → xoá thẳng)
  và xoá luôn thư mục `Clippings/` đã rỗng.
- **Hệ quả cần theo dõi:** §18 quy định Web Clipper đổ về `raw/articles/`. Nếu
  `Clippings/` tự mọc lại thì đó là dấu hiệu **cấu hình clipper vẫn trỏ sai chỗ**
  — sửa cấu hình clipper chứ đừng gộp thư mục thủ công lần nữa.
- **Sau khi xoá:** `doctor` SẠCH · `--check-all` 14/14 (100%) · 63/63 test OK.

## DEC-0008 — Audit G3: 5 file verified/ KHÔNG đủ điều kiện G3 chuẩn

- **Ngày:** 2026-08-16 · **Bởi:** Ana (chạy `audit_graph.py`), BOSS review
- **Bằng chứng:** chạy `python audit_graph.py` → 5/5 file trong `knowledge/verified/` thiếu field bắt buộc G3:
  - Thiếu `promoted` (ngày BOSS duyệt), `verified` (ngày verified), `approved_by` (phải là BOSS), `promoted_from` (CLM-xxxx nguồn), `recheck_after` (+90 ngày)
  - `independent_sources` = 1 (CLM-0001,0003,0004,0006) hoặc 0 (CLM-0007) — **thiếu ≥2 nguồn độc lập** theo luật G3 §20
  - Tags vẫn là `claim/proposed` chứ không có `claim/verified`
- **Quyết định:** 5 claim này **KHÔNG đủ điều kiện G3** (chỉ có status: verified trong frontmatter nhưng thiếu bằng chứng quy trình). Cần:
  1. BOSS xác nhận từng claim có thực sự đã được duyệt không
  2. Nếu đã duyệt → bổ sung field `promoted`, `verified`, `approved_by: BOSS`, `promoted_from`, `recheck_after`, tag `claim/verified`
  3. Nếu chưa duyệt → hạ status về `supported`/`proposed`, chuyển về `queue/verification-review.md`
  4. Tìm nguồn độc lập thứ 2 cho từng claim (hiện chỉ 1 nguồn Donnie Chu)
- **Hệ quả:** Vault hiện có 5 "verified" giả — audit_graph.py sẽ báo đỏ cho đến khi sửa.
