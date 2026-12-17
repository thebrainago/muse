# J0153 — TY_LE.md: kết quả 10 luật trên test khóa (chấm một lần sau khóa)

Alias: muse05. Khóa: `DU_DOAN_TEST.csv` commit a3bec25 (trước khi ghép nhãn).
Đăng ký: `DANG_KY_TRUOC.md` commit f20fc3e. Chạy lại: `python3 verify.py`
(từ thư mục job này) hoặc `code/score.py`; số dưới đây khớp `results.json`.

## Mẫu thực tế (quan trọng)

Bộ mẫu J0152 là **partial: n=213** (mục tiêu ≥400 chưa đạt). Test có 109 ca,
94 ca có trụ Chân Thái Dương Thời. Sau khi lọc ca có nhãn từng bài + có trụ
Chân Thái Dương Thời, mẫu chấm từng luật: giau_lon n=42, hon_nhan n=9,
tho n=42, tai_tieng n=67. **n_test < 200 ở mọi bài** — tiêu chí mẫu của đề
không đạt ngay từ dữ liệu hiện có; kết quả dưới đây vẫn là số thật trên test
khóa, và job nộp `partial` vì lý do này (chi tiết `KHOANG_TRONG.md`).

## Kết quả test (10 phép kiểm chính)

Precision = tỷ lệ nhãn đúng bằng lớp luật dự đoán, trong các ca bắn.
Nền = tỷ lệ lớp mà luật dự đoán trong các ca có nhãn của bài đó (test).
p hoán vị: xáo nhãn trong test 10.000 lần, seed 2078603574 (từ sha256 của
`J0153-20261217`, cộng offset theo mã luật), một phía (precision cao hơn).
q = Benjamini–Hochberg trên cả 10 p. ĐẠT cần đồng thời: precision ≥70%,
n_fired ≥15, cận dưới Wilson > nền, q<0,05.

| Luật | Bài | Hướng | n_test | n_fired | Precision | Coverage | Nền | Wilson 95% | p hoán vị | q BH | ĐẠT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MP01 Tài Khố mở ở Chủ | giau_lon | →1 | 42 | 5 | 60,0% (3/5) | 11,9% | 45,2% | [23,1%; 88,2%] | 0,4154 | 1,0000 | Không |
| MP02 Thực/Thương chế Quan Sát (Chủ) | giau_lon | →1 | 42 | 7 | 57,1% (4/7) | 16,7% | 45,2% | [25,0%; 84,2%] | 0,3871 | 1,0000 | Không |
| MP03 Tỷ Kiếp đoạt Tài không chế | giau_lon | →0 | 42 | 0 | — (0 ca bắn) | 0,0% | 54,8% | [0,0%; 100,0%] | 1,0000 | 1,0000 | Không |
| MP04 Lộc không bị Xung | tho | →1 | 42 | 7 | 28,6% (2/7) | 16,7% | 66,7% | [8,2%; 64,1%] | 0,9972 | 1,0000 | Không |
| MP05 Ấn Khố mở ở Chủ | tho | →1 | 42 | 1 | 100,0% (1/1) | 2,4% | 66,7% | [20,7%; 100,0%] | 0,6661 | 1,0000 | Không |
| MP06 Tân chế Chủ (phản cục) | tai_tieng | →1 | 67 | 39 | 15,4% (6/39) | 58,2% | 9,0% | [7,2%; 29,7%] | 0,0299 | 0,2990 | Không |
| MP07 Chủ chế công ≥2 | tai_tieng | →0 | 67 | 51 | 92,2% (47/51) | 76,1% | 91,0% | [81,5%; 96,9%] | 0,4379 | 1,0000 | Không |
| MP08 Hợp công Chủ | hon_nhan | →1 | 9 | 8 | 62,5% (5/8) | 88,9% | 66,7% | [30,6%; 86,3%] | 1,0000 | 1,0000 | Không |
| MP09 Phá công | hon_nhan | →0 | 9 | 9 | 33,3% (3/9) | 100,0% | 33,3% | [12,1%; 64,6%] | 1,0000 | 1,0000 | Không |
| MP10 Hóa công Thực→Tài→Quan (Chủ) | giau_lon | →1 | 42 | 26 | 46,2% (12/26) | 61,9% | 45,2% | [28,8%; 64,5%] | 0,5718 | 1,0000 | Không |

**Kết luận: 0/10 luật đạt.** Không luật nào thỏa cả bốn điều kiện.

Đọc kỹ từng trường hợp dễ gây hiểu lầm:

- MP07 precision 92,2% nhưng nền lớp 0 là 91,0%: luật chỉ dự đoán lớp đa số
  ("không tai tiếng"), cận dưới Wilson 81,5% < nền 91,0%, p=0,44. Không đạt.
- MP06 p thô = 0,0299 (duy nhất <0,05) nhưng q=0,299 sau hiệu chỉnh 10 phép
  kiểm, và precision 15,4% ≪ 70%. Không đạt.
- MP05 precision 100% trên đúng 1 ca bắn; MP03 không bắn ca nào trên test.
  Cả hai vô dụng thực tế ở mẫu này (coverage ~0).
- MP08/MP09: bài hon_nhan test chỉ có 9 ca có nhãn (6 lớp 1, 3 lớp 0 sau lọc
  Chân Thái Dương Thời); train hon_nhan không có ca lớp 0 nào. Không kết luận
  được gì cho bài này ở mẫu hiện tại.

## Số train tương ứng (để thấy độ co lại, không dùng để chọn luật)

| Luật | n_train | n_fired | Precision train | Nền train |
|---|---|---|---|---|
| MP01 | 38 | 1 | 100,0% (1/1) | 55,3% |
| MP02 | 38 | 7 | 42,9% (3/7) | 55,3% |
| MP03 | 38 | 1 | 100,0% (1/1) | 44,7% |
| MP04 | 35 | 9 | 66,7% (6/9) | 74,3% |
| MP05 | 35 | 4 | 75,0% (3/4) | 74,3% |
| MP06 | 61 | 35 | 2,9% (1/35) | 6,6% |
| MP07 | 61 | 47 | 91,5% (43/47) | 93,4% |
| MP08 | 5 | 5 | 100,0% (5/5) | 100,0% |
| MP09 | 5 | 5 | 0,0% (0/5) | 0,0% |
| MP10 | 38 | 22 | 54,5% (12/22) | 55,3% |

Train và test đều không có luật nào vượt nền một cách thuyết phục; các
precision 100% trên train đều là mẫu bắn 1–5 ca. Đây là kết quả thật của
phương pháp "ít luật, đăng ký trước" trên mẫu hiện có: **không tìm thấy luật
cổ điển nào trong 10 luật đã đăng ký vượt được nền trên test khóa**.
