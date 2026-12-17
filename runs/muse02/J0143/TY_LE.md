# J0143 — TY_LE (tỷ lệ, nền chéo, hoán vị, vùng kết luận)

Mọi con số tính bằng `code/thong_ke.py` từ `NHAN_DINH_TRUOC.csv` (commit 2bd6d253323d2510736b1412c34674760f3c1d08) và `SU_KIEN.csv`. Nền chéo: cửa sổ người i chấm trên tiểu sử người j, mọi cặp i≠j (120×119 lượt). Hoán vị 1000 lần, seed 20261220, p = (số lần ≥ quan sát + 1)/1001; phân vị 95% kiểm tra bằng chạy lại đúng seed, khớp ở mọi phân tích; p tính thêm 100000 lần cùng seed cho tiêu chí chính, cửa sổ phụ và phân tích gộp.

## Tiêu chí chính (mục 6.2)

U2 cửa sổ chính (trung vị ba nhóm luận mù) trên danh mục biến cố chặt (mục 2.1): **7/120 = 5,8%**, nền chéo **5,9%**, chênh **−0,0 điểm**, p hoán vị **0,5674** (100000 lần: 0,5739); trung bình hoán vị 5,8%, phân vị 95% là 9,2%. Khoảng Wilson 95% của tỷ lệ trúng: [2,9%, 11,6%]. Bảy ca trúng: NV14 Ambartsumian, NV44 van Appledorn, NV48 Bronstein, NV56 Bagirov, NV62 H. D. Babcock, NV71 Ayrton, NV108 L. D. Adams (chi tiết ở CHAM_DIEM.md).

Kiểm tra độ bền đăng ký trước: dịch cửa sổ −2 năm cho 6/120 (p = 0,7612), dịch +2 năm cho 9/120 (p = 0,1908); theo khung, F1 2/30 (nền 8,0%), F2 2/30 (nền 6,3%), F3 1/30 (nền 4,8%), F4 2/30 (nền 6,4%) — F2 và F4 có hướng dương yếu nhưng không khung nào gần ý nghĩa.

**Vùng kết luận: KHÔNG ĐẠT.** p = 0,5674 ≥ 0,10, thuộc vùng không đạt của mục 6.2. Theo đăng ký, U2 hạ xuống "tín hiệu hai mẫu nhỏ không lặp lại ở mẫu khẳng định" và toàn bộ chương trình G1 đóng lại: không chạy thêm mẫu thứ tư để cứu, không sửa quy tắc U2 trên cùng dữ kiện này. Cửa sổ U2 không được dùng để luận biến cố cho từng lá số.

## Mật độ biến cố thực tế so với mô hình lực

Danh mục chặt cho mật độ biến cố thấp hơn nhiều so với kịch bản lực đã mô phỏng: 97 biến cố chính trên 120 người (mat_than 65, benh 11, tu_toi 9, mat_vi_tri 7, tai_san 5); 64/120 người (53%) không có biến cố chính nào định năm được (F1 14, F2 15, F3 17, F4 18). Nền chéo quan sát 5,9% thấp hơn nền 13,6% của kịch bản trung tâm. Ở mật độ này, chênh quan sát −0,0 điểm là kết quả null sạch: tỷ lệ trúng bằng đúng nền chéo, không phải thiếu lực che một hiệu ứng vừa — khoảng Wilson [2,9%, 11,6%] loại trừ hiệu ứng cỡ 24,6% của kịch bản trung tâm.

## Phân tích phụ đăng ký trước (mục 6.3)

1. **Cửa sổ phụ thuật toán đơn lẻ:** 7/120 = 5,8%, nền chéo 5,3%, p = 0,4845 (100000 lần: 0,4647). Thuật toán đóng băng không thay được đồng thuận ba nhóm và cũng không cho tín hiệu; kết quả âm này ghi rõ có thể do trọng số đóng băng sai, không tự nó bác quy tắc 6/7 — nhưng cùng với tiêu chí chính âm, không còn quy trình dự đoán nào của U2 đứng vững.
2. **Danh mục phụ (biên giới) với cửa sổ chính:** 8/120 = 6,7%, nền chéo 9,3%, p = 0,9161. Tín hiệu không nằm ở biến cố biên giới. Chính+phụ gộp (tham khảo): 14/120, nền 14,4%, p = 0,8661.
3. **Tách loại (p thô, đa kiểm định):** benh 1/120 (p = 0,8472), mat_vi_tri 4/120 (p = 0,4426), mat_than 5/120 (p = 0,9271), tu_toi 0/120 (p = 1,0000), tai_san 0/120 (p = 1,0000), tu_vong 6/120 (p = 0,4665). Không loại nào vượt nền.
4. **Đối chứng âm U4:** 17/118 = 14,4%, nền chéo 14,1%, p = 0,5115 (mốc đỉnh thay thế: 11/114, p = 0,9131). U4 không vượt nền như kỳ vọng; quy trình chọn vận không bắt mật độ biến cố chung — nó cũng không bắt được cơ chế U2.
5. **Phân tầng:** giới nữ 3/60 (p = 0,7542), nam 4/60 (p = 0,5255); sinh 1850–1899: 3/44 (p = 0,8851), 1900–1949: 4/66 (p = 0,2997), 1950+: 0/10 (nền 0,0%, không có biến cố chính nào trong tầng). Không tầng nào vượt nền.
6. **Độ nhạy:** từng nhóm luận — g1 6/120 (p = 0,6454), g2 6/120 (p = 0,4805), g3 8/120 (p = 0,3946); ba nhóm trùng đại vận ở 20/120 ca. Loại từng khung một: p từ 0,4785 đến 0,6793. Lá số biến thể ngày sinh: 16 người có biến thể, lá số chính trúng 0/16, lá số biến thể trúng 1/17.
7. **Gộp ba mẫu (phân tích phụ đã đăng ký):** J0117+J0132 phân loại lại theo danh mục chặt cho 9/57 = 15,8%, nền chéo 9,4%, p = 0,0639; gộp với J0143: 16/177 = 9,0%, nền chéo 7,3%, p = 0,2038 (100000 lần: 0,2052). Phân tích gộp không cứu được kết luận và không đổi tiêu chí chính của từng đề.

## Đọc kết quả

Mẫu khẳng định n = 120, đăng ký trước, định nghĩa chặt, quy trình trung vị ba nhóm giữ nguyên: U2 trúng đúng bằng nền chéo. Hai mẫu nhỏ trước (J0117 U2 9/27, J0132 11/30) không lặp lại. Đây là kết quả dứt khoát thuộc vùng không đạt đã chốt trước khi chạy; theo đăng ký, chương trình kiểm chứng G1 cho Manh Phái đóng lại ở thành phần ứng kỳ, và U2 không còn là thành phần ứng cử cho cổng G1.
