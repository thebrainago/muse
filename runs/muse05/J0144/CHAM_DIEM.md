# CHAM_DIEM — Cách chấm và kết quả từng phía

## Quy trình đã chạy đúng thứ tự đăng ký

1. DANG_KY_TRUOC.md commit và push riêng ngày 2026-12-17 trước khi chọn mẫu (mã commit và sha256 ở NOTES.md).
2. Chọn 100 người đầu khung KHUNG_MAU.csv của J0142 theo thứ tự A→Z (UV001–UV100): 91 mức AA, 9 mức A, sinh 1852–1952, 53 ca giờ tròn. Không ca nào bị loại ở khâu duyệt vì khung đã loại trừ J0086/J0109/J0111/J0121/J0136 và mọi ca thỏa tiêu chuẩn 3.1 trên dữ kiện khung. Hồ sơ chọn mẫu NHAN_VAT.csv không ghi ngày/năm/tuổi mất. Danh sách J0099 không có trong repo nên không đối chiếu thêm được, ghi ở KHOANG_TRONG.md.
3. Dự đoán sinh bằng code/tho70.py từ dữ kiện sinh ẩn danh: Shani nhà 1/4/5/7/9/10 hoặc Guru nhà 1/5/9 thì dự đoán thọ trên 70. Nơi sinh ngoài bảng gốc của script được bổ sung tọa độ OpenStreetMap Nominatim và múi giờ chuẩn theo quy ước đóng băng, ghi trong code và NOTES.md. NHAN_DINH_TRUOC.csv commit và push riêng trước khi tra tuổi mất: dự đoán 1 có 67 ca, dự đoán 0 có 33 ca.
4. Chỉ sau bước 3 mới tra tuổi mất vào SU_KIEN.csv: 87 ca qua Wikidata (khớp năm sinh) và Wikipedia/cáo phó, 13 ca còn lại tra web từng ca. 100/100 ca có năm mất, 97/100 có ngày mất đầy đủ; 3 ca chỉ năm mất (C007, C023, C091) chấm theo năm mất trừ năm sinh như đăng ký.

## Chấm

Kết cục thọ trên 70 khi tuổi mất từ 70 trở lên, hiệu chỉnh sinh nhật khi có ngày mất đầy đủ. Trúng 55/100, nền đa số 52/100, hoán vị p = 0,2394 — không đạt tiêu chí chính (chi tiết TY_LE.md). Ma trận: dự đoán 1/thật 1 = 37, dự đoán 1/thật 0 = 30, dự đoán 0/thật 0 = 18, dự đoán 0/thật 1 = 15.

## Ca mâu thuẫn dữ kiện, không đổi kết cục

- C017 Henry Armetta: ngày sinh Wikipedia 1888-07-04 khác khung 1887-05-16; mất 1945, tuổi 57–58, kết cục 0 cả hai phía. Dự đoán đã đóng băng theo dữ kiện khung, không sửa sau.
- C036 Bob Bellinger: năm sinh Wikidata 1913 khác khung 1912; mất 1955, kết cục 0 cả hai phía.
- C041 Georges Biscot: năm mất Wikidata 1944/1945; tuổi 58–59, kết cục 0.
- C065 George Hammack: năm mất 1994 (SSDI) so 1995 (tiểu sử chiêm tinh), chưa chắc; tuổi 46–47, kết cục 0.
- C057 Boyd Baker Coman: chỉ nguồn yếu HumanDesign.ai cho ngày mất 1935; tuổi 63, kết cục 0 nếu đúng. Ghi chưa chắc trong SU_KIEN.csv.
- C081 Eva Magni: năm sinh nguồn ngoài 1906/1909 so khung 1908; mất 2005, kết cục 1 cả ba phía.
