# CHAN_DOAN_THONG_KE J0168

Test n=42 (giau_lon/tho) và n=9 (hon_nhan): fired 1–13, mọi luật dưới ngưỡng fired>=15 của cổng nên **không luật nào có thể đạt cổng dù precision 100%** ở cỡ test này. Mô phỏng code/power.py: nền 0,5, fired 15 cần 13 hit (86,7%), fired 25 cần 20 (80%), fired 60 cần 42 (70%). Công suất khi precision thật 80%, coverage 20%: n_test 42 → 0,5%; 100 → 51,1%; 200 → 90,4%; 400 → 98,7% (nền 0,5). Cần n_test khoảng 200 cho mỗi bài toán, tức khung toàn mẫu khoảng 400+ có nhãn đầy đủ.

Nguyên nhân 0/8: thiếu mẫu/nhãn là chính (n=213<400, hon_nhan test 9, lanh_dao trống), luật hiếm, cổng fired>=15 không thể đạt ở n_test=42; hiệu ứng thật: TV07/TV08/TV10 lift âm, TV02/TV03 dương nhưng q BH 0,52/0,55. Nhãn tho <55 khung vs <60 đề là không nhất quán đã ghi. Lỗi engine: không phát hiện.
