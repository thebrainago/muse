# J0176 — muse10 final report (transcribed from chat; thread /thread/ddf1dc85-5a15-4cab-a0c8-a6a9b5d2e67d)

**Trạng thái: partial.** Kiểm định chạy đến cùng và có kết quả trung thực chưa luật nào đạt kiểm định.

| Hạng mục | Kết quả thật |
|---|---|
| Bộ dữ liệu + n | J0175 chưa có trong repo công khai; dùng `adb_master_400` (Rodden AA 188 / A 25, có giờ sinh), hợp nhất đặc trưng Tử Vi từ `runs/muse05/J0170/dataset.csv`. **n=213 ca** (loại 32 ca thiếu giờ; không có Chân Thái Dương Thời) |
| Đăng ký trước | `DANG_KY_TRUOC.md` sha256 `68aebb327c75a9fd81960020123e8c794ef350f5c46df9f9…` ghi trước khi chấm test, cổng không đổi. Lưu ý: test đã từng ghi không còn mù hoàn toàn |
| Số luật kiểm được theo hệ | Tổng **183 luật** (Manh Phái 72, Tử Vi 98, Human Design 13); Phái 15, Tử Vi 22, Human Design 13. Còn lại khong_co_nhan / khong_dich_duoc 30, thieu_mau 27, chưa đủ bằng chứng |
| Verified / candidate / rejected / khong_kiem_duoc | **0 / 1 / 5 / 177**. Candidate duy nhất HD07 (center_Sacral=1 – 31/42, precision 0,581, nền 0,452, lift 1,284, p=0,0054, q_BH qua FDR. Rejected: MP042, MP048, HD01, N01, N04 |
| Hội tụ 3 hệ | Chỉ giàu_lớn chấm được (chọn luật chỉ trên train, trong số … nhưng điểm >0 ở 42/42 ca nên precision bằng đúng nền (l… tho/tai_tieng/hon_nhan không chấm được; adapter J0173 kh… không nối được vì nhân không có năm sự kiện |
| Smoke muse-powerpack v2 | **FAIL**: clone công khai `thebrainago/muse-inbox` đòi đăng nhập theo quy tắc nền install/smoke v2 không chạy được. [các xkít (…-help OK); web-read/gh-read/yt-read (metadata, ph… FAIL vì thiếu tool, chưa gọi YouTube nên không có mã 403/…] |
| Tests | 17/17 pass |
| Đường dẫn đã nộp | `~/workspace/out/J0176/` + zip, mirror `/work/out/J0176/`, `/work/out/J0176.zip`; 23 file, zip 90.468 byte, sha256 h… manifest hash kiểm lại 0 sai. **Không commit/push GitHub** |

Giới hạn quan trọng: n=213 < 250 và power thấp (xem POWER_CHECK.md); nhãn lanh_dao/nghe_thuat/ly_hon trong nền luật thuần lãnh đạo/sự nghiệp/tính cách ghi khong_co_nhan, không ép nhãn; không chạy code engine của repo đầu vào — chỉ đọc rules/dataset (đặc trưng dạng văn bản và tự viết hàm bẩn luật; nền đặc trưng kế thừa engine gốc; bảng đặc trưng Tử Vi thiếu Thiên Di/Tật Ách/giáp cung khiến nhiều luật khong_dich_duoc; proxy tai_tieng/hon_nhan yếu.

Gói nộp gồm `DANG_KY_TRUOC.md` (+ .sha256), `VERIFIED_RULES.json` (183 luật kèm trạng thái, thống kê, cách dùng khi luận giải), `KET_QUA_LUAT.csv` (183 dòng, 41 cột), `POWER_CHECK.md`, `REPORT.md`, `HOI_TU.json`, `SMOKE_TEST_V2.json`, `SUMMARY.md`, `KHOANG_TRONG.md`, `NOTES.md`, `TEST_REPORT.md`, `MANIFEST.json`, `code/` và `tests/`.

Đính kèm: J0176.zip (nút Download trong muse10 bấm 2 lần, cả hai lần đều fail im lặng — không có file tải về).
