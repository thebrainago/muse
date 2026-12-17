# TY_LE — Tỷ lệ nền, hoán vị và tiêu chí chính

Mẫu 100 người (UV001–UV100 của khung J0142, duyệt A→Z, không ca nào bị loại ở khâu duyệt), dự đoán đóng băng ở commit nhận định trước khi tra tuổi mất (xem NOTES.md). Mọi số tính lại bằng `code/thong_ke.py` từ NHAN_VAT.csv, NHAN_DINH_TRUOC.csv, SU_KIEN.csv.

## Tiêu chí chính duy nhất

- Trúng **55/100 = 55,0%**.
- Kết cục thật thọ trên 70: 52/100 = 52,0%; nền đa số **52,0%**.
- Dự đoán thọ trên 70: 67/100 — quy tắc dự đoán dương nhiều hơn thực tế 15 ca.
- Hoán vị 10.000 lần, seed 20261220: trung bình 50,63 ca (50,6%), phân vị 95 là 59 ca (59,0%), **p = 0,2394**.
- Tiêu chí đăng ký: trúng cao hơn nền đa số VÀ p < 0,05. Vế một đạt danh nghĩa (55,0% > 52,0%), vế hai không đạt.

**Kết luận thẳng: KHÔNG ĐẠT.** Mệnh đề thọ trên 70 không qua chuẩn G1 ở phép lặp lại này. Theo đăng ký J0142 mục 1, hướng câu nhị phân cơ học theo bhava đóng lại; phép kiểm Vedic sau đó phải bắt đầu từ quy tắc ứng kỳ đóng băng mới, không cứu bằng phân tầng phụ.

## Ma trận nhầm lẫn

|  | Thật thọ ≥ 70 | Thật thọ < 70 |
|---|---:|---:|
| Dự đoán 1 | 37 | 30 |
| Dự đoán 0 | 15 | 18 |

Quy tắc bắt được 37/52 ca thọ trên 70 nhưng báo dương sai 30/48 ca thọ dưới 70; độ chính xác phía dự đoán 0 là 18/33 = 54,5%.

## So với J0111 Q2

J0111 Q2 đạt 15/22 = 68,2% so nền 54,5%, nhưng được chọn sau khi thấy năm câu. Lặp lại trên mẫu mới độc lập n = 100 cho 55,0% so nền 52,0%, p = 0,2394 — co lại đúng hướng kỳ vọng của đăng ký và không còn ý nghĩa thống kê. Gộp hai mẫu không phải tiêu chí đăng ký và không dùng để kết luận.

## Phân tầng phụ đăng ký trước (chỉ báo cáo)

| Tầng | n | Trúng | Nền tầng |
|---|---:|---:|---:|
| AA | 91 | 50 = 54,9% | 52,7% |
| A | 9 | 5 = 55,6% | 55,6% |
| Nam | 78 | 42 = 53,8% | 55,1% |
| Nữ | 22 | 13 = 59,1% | 77,3% |
| Sinh 1850–1899 | 49 | 30 = 61,2% | 51,0% |
| Sinh 1900–1949 | 48 | 24 = 50,0% | 56,2% |
| Sinh 1950+ | 3 | 1 = 33,3% | 66,7% |
| Loại giờ tròn | 47 | 23 = 48,9% | 51,1% |

Độ nhạy Lagna ±30 phút: dịch −30 phút đổi dự đoán 12 ca, trúng 57/100; dịch +30 phút đổi 13 ca, trúng 52/100. Khoảng độ nhạy chứa cả kết quả trên và dưới mức quan sát, cho thấy giờ sinh tròn lịch sử (53/100 ca giờ tròn) là nguồn bất định lớn, nhưng tiêu chí chính không đổi theo đăng ký.
