# J0138 — BANG_G1 (bảng cổng G1 tính lại từ file chi tiết)

Bảng này tổng hợp 21 bộ đầu vào của đề J0138. Mọi con số được tính lại bằng `code/tinh_lai_g1.py` từ file chi tiết của từng job gốc; cột nguồn trong `BANG_G1.csv` ghi đường dẫn file cho từng dòng. Khi số tính lại khác số trong SUMMARY/TY_LE của job gốc, cả hai số đều được ghi (cột `so_bao_cao_goc` và `chenh_lech_tinh_lai` trong CSV).

## Cách đọc

- **Nền đa số**: với câu nhị phân, tỷ lệ đúng của chiến lược luôn chọn đáp án đa số trong mẫu, `max(p, 1−p)` theo từng câu rồi gộp có trọng số theo số ô chấm được.
- **Nền chéo**: với mệnh đề cửa sổ tuổi, tỷ lệ trúng khi chấm cửa sổ của người khác trên tiểu sử của người có mệnh đề chấm được (mọi cặp i≠j), giữ nguyên độ dài cửa sổ và phân bố tuổi sự kiện của mẫu.
- **AUC**: với bộ sự kiện/đối chứng Kỳ Môn, xác suất điểm của một sự kiện thật cao hơn điểm của một đối chứng; nền là 0,50.
- **p hoán vị**: tỷ lệ lần xáo trộn (gán lại lá số/vectơ dự đoán cho tiểu sử khác) cho kết quả bằng hoặc tốt hơn kết quả thật, cộng 1 ở tử và mẫu. Seed và số lần hoán vị của từng job gốc được giữ khi job gốc đã ghi; các p mới của J0138 ghi rõ trong CSV.
- **Vượt nền thống kê**: tỷ lệ trúng cao hơn nền tương ứng **và** p < 0,05. Tỷ lệ cao hơn nền mà p ≥ 0,05 chỉ là vượt nền danh nghĩa, không tính là đạt.
- **Đạt tối thiểu G1 ở một dòng**: mẫu từ 20 ca, dự đoán ghi trước khi đối chiếu kết cục, vượt nền thống kê, và dòng đó là tiêu chí chính (hoặc đồng chính) đã đăng ký — không phải thành phần chọn sau khi thấy kết quả.

## Bảng chính theo 21 job đầu vào

| Job | Môn | Bộ chính | Số ca | Trúng | Nền | p | Đăng ký trước | Đóng băng | Mù | Hồi tố | Đạt tối thiểu G1 | Nguồn |
|---|---|---|---:|---|---:|---:|---|---|---|---|---|---|
| J0082 | Kỳ Môn | Bàn chuyển bàn cơ học — ca đoán được | 22 | 11/16 = 68,8% | 63,6% | 0,2942 | không | một phần | không | có | không | runs/muse01/J0082/CHAM_DIEM.md; runs/muse01/J0082/SU_KIEN.csv |
| J0083 | Kỳ Môn | Rubric điểm hung ngưỡng ≥2 | 28 | 11/28 = 39,3% | 75,0% | 0,6924 | không | một phần | không | có | không | runs/muse05/J0083/CHAM_DIEM.md; runs/muse05/J0083/SU_KIEN.csv |
| J0084 | Manh Phái | 75 mệnh đề tự chọn — trúng chặt (bản gốc không nền; nền ở J0108) | 15 | 18/75 = 24,0% | không có | không có | không có file đăng ký | có | có | không | không | runs/muse02/J0084/CHAM_DIEM.md |
| J0085 | Manh Phái | 54 nhận định của 9 người đầu — trúng nghiêm ngặt (hồi tố) | 9 | 34/54 = 63,0% | không có | không có | không | không | không | có | không | runs/muse03/J0085/CHAM_DIEM.md; runs/muse03/J0085/CA.md |
| J0086 | Vedic | 75 nhận định — khớp hẳn (hồi tố) | 15 | 58/75 = 77,3% | không có | không có | không | không | không | có | không | runs/muse04/J0086/CHAM_DIEM.md; runs/muse04/J0086/CA.md |
| J0106 | Kỳ Môn | Nhánh A can năm — 4 câu nhị phân (nhánh B: 45,5%, p = 0,9908) | 22 | 45/88 = 51,1% | 63,6% | 0,8797 | một phần | có | không | có | không | runs/muse01/J0106/NHAN_DINH_TRUOC.csv; runs/muse01/J0106/CA.md |
| J0107 | Manh Phái | Gộp 8 câu nhị phân Q1–Q8 | 24 | 103/191 = 53,9% | 72,3% | 0,4451 | một phần | có | có | không | không | runs/muse02/J0107/NHAN_DINH_TRUOC.csv; runs/muse02/J0107/CHAM_DIEM.md |
| J0108 | Manh Phái | Chấm lại nhị phân J0084 — tổng mệnh đề (chấm lại J0084; đối chứng 12 người riêng) | 15 | 49/74 = 66,2% | 46,9% | 0,001 | không | một phần | có | không | không | runs/muse02/J0108/ANH_XA_NHAN_DINH.csv |
| J0109 | Vedic | Gộp 5 câu nhị phân | 24 | 59/120 = 49,2% | 71,7% | 0,8934 | một phần | có | một phần | một phần | không | runs/muse03/J0109/NHAN_DINH_TRUOC.csv; runs/muse03/J0109/CA.md |
| J0111 | Vedic | Chấm lại cơ học 23 người — gộp 5 câu | 23 | 53/114 = 46,5% | 57,9% | 0,6997 | không | một phần | một phần | một phần | không | runs/muse04/J0111/NHAN_DINH_TRUOC.csv; runs/muse04/J0111/ANH_XA_NHAN_DINH.csv |
| J0112 | Kỳ Môn | Phân biệt sự kiện/đối chứng — Sách bổ (siêu thần: AUC 0,480) | 40 | AUC 0,599 | 50,0% | 0,1383 | không có file đăng ký | một phần | có | một phần | không | runs/muse04/J0112/CHAM_DIEM.md; runs/muse04/J0112/THOI_DIEM.csv |
| J0113 | Manh Phái | Gộp 4 câu nhị phân | 24 | 51/96 = 53,1% | 61,5% | 0,125 | một phần | có | không | một phần | không | runs/muse05/J0113/NHAN_DINH_TRUOC.csv; runs/muse05/J0113/CHAM_DIEM.md |
| J0117 | Manh Phái | Gộp U1–U4 (tiêu chí chính) | 27 | 20/92 = 21,7% | 15,8% | 0,0759 | có | có | có | không | không | runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv |
| J0118 | Manh Phái | H1 R ≥ 0,55 → lãnh đạo tối cao (H2, H3 cũng không đạt (0/3)) | 112 | 62/112 = 55,4% | 80,4% | 0,3687 | có | có | một phần | một phần | không | runs/muse02/J0118/CHI_SO_TRUOC.csv; runs/muse02/J0118/KET_QUA_THAT.csv |
| J0119 | Kỳ Môn | Nhánh B can ngày — 5 câu (nhánh A: 54,2%, p = 0,6848) | 24 | 74/120 = 61,7% | 80,0% | 0,0943 | có | có | một phần | không | không | runs/muse03/J0119/NHAN_DINH_TRUOC.csv; runs/muse03/J0119/NHAN_VAT.csv |
| J0121 | Vedic | Gộp cửa sổ ứng kỳ V1–V4 | 24 | 12/89 = 13,5% | 16,7% | 0,897 | có | có | một phần | không | không | runs/muse04/J0121/NHAN_DINH_TRUOC.csv; runs/muse04/J0121/SU_KIEN.csv |
| J0122 | Kỳ Môn | Phân biệt sự kiện/đối chứng — Sách bổ (siêu thần: AUC 0,473) | 80 | AUC 0,527 | 50,0% | 0,3512 | có | có | có | không | không | runs/muse04/J0122/DIEM_TRUOC.csv; runs/muse04/J0122/THOI_DIEM.csv |
| J0123 | Manh Phái | Gộp cửa sổ H1/H2/L1/L2 | 24 | 14/94 = 14,9% | 15,9% | 0,6721 | có | có | một phần | không | không | runs/muse05/J0123/NHAN_DINH_TRUOC.csv; runs/muse05/J0123/SU_KIEN.csv |
| J0124 | Manh Phái (Tử Bình đảng thế) | Chỉ số đảng thế đại vận — ngưỡng thuận ≥ 0 | 24 | 84/155 = 54,2% | 61,9% | 0,2711 | có | có | một phần | một phần | không | runs/muse05/J0124/DAI_VAN.csv; runs/muse05/J0124/NHAN_DINH_TRUOC.csv |
| J0132 | Manh Phái | U2 chính — cửa sổ trung vị ba nhóm | 30 | 11/30 = 36,7% | 22,8% | 0,039 | có | có | một phần | không | có | runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv |
| J0136 | Vedic | Gộp V1–V4 (Chandra Lahiri, không Lagna) | 30 | 61/120 = 50,8% | 75,0% | 0,892 | có | có | một phần | không | không | runs/muse05/J0136/NHAN_DINH_TRUOC.csv; runs/muse05/J0136/SU_KIEN.csv |

Chỉ một dòng trong toàn bộ 78 dòng của `BANG_G1.csv` đạt tối thiểu G1: U2 chính của J0132. Mọi dòng còn lại trượt ít nhất một điều kiện — mẫu dưới 20, hồi tố, không nền, p ≥ 0,05, hoặc chỉ là thành phần phụ của một tiêu chí chính không đạt.

## Chi tiết Manh Phái

| Job | Bộ phân tích | Mức | Vai trò | Ca | Trúng | Nền | Chênh (điểm %) | p | Vượt nền thống kê | Nguồn chi tiết |
|---|---|---|---|---:|---|---:|---:|---:|---|---|
| J0084 | 75 mệnh đề tự chọn — trúng chặt | chính | chính | 15 | 18/75 = 24,0% | không có |  | không có | chưa đủ | runs/muse02/J0084/CHAM_DIEM.md |
| J0084 | 75 mệnh đề tự chọn — trúng mở rộng (trúng + một phần) | phụ | phụ | 15 | 60/75 = 80,0% | không có |  | không có | chưa đủ | runs/muse02/J0084/CHAM_DIEM.md |
| J0085 | 54 nhận định của 9 người đầu — trúng nghiêm ngặt | chính | chính | 9 | 34/54 = 63,0% | không có |  | không có | chưa đủ | runs/muse03/J0085/CHAM_DIEM.md; runs/muse03/J0085/CA.md |
| J0085 | 54 nhận định — trúng + trúng phần | phụ | phụ | 9 | 51/54 = 94,4% | không có |  | không có | chưa đủ | runs/muse03/J0085/CHAM_DIEM.md |
| J0107 | Gộp 8 câu nhị phân Q1–Q8 | chính | chính | 24 | 103/191 = 53,9% | 72,3% | -18,3 | 0,4451 | không | runs/muse02/J0107/NHAN_DINH_TRUOC.csv; runs/muse02/J0107/CHAM_DIEM.md |
| J0107 | Thành phần Q1 | thành phần | phụ | 24 | 15/24 = 62,5% | 62,5% | 0,0 | 1,0 | không | runs/muse02/J0107/NHAN_DINH_TRUOC.csv; runs/muse02/J0107/CHAM_DIEM.md |
| J0107 | Thành phần Q2 | thành phần | phụ | 24 | 12/24 = 50,0% | 66,7% | -16,7 | 0,1644 | không | runs/muse02/J0107/NHAN_DINH_TRUOC.csv; runs/muse02/J0107/CHAM_DIEM.md |
| J0107 | Thành phần Q3 | thành phần | phụ | 24 | 9/23 = 39,1% | 78,3% | -39,1 | 0,6067 | không | runs/muse02/J0107/NHAN_DINH_TRUOC.csv; runs/muse02/J0107/CHAM_DIEM.md |
| J0107 | Thành phần Q4 | thành phần | phụ | 24 | 15/24 = 62,5% | 83,3% | -20,8 | 0,7757 | không | runs/muse02/J0107/NHAN_DINH_TRUOC.csv; runs/muse02/J0107/CHAM_DIEM.md |
| J0107 | Thành phần Q5 | thành phần | phụ | 24 | 13/24 = 54,2% | 54,2% | 0,0 | 0,6432 | không | runs/muse02/J0107/NHAN_DINH_TRUOC.csv; runs/muse02/J0107/CHAM_DIEM.md |
| J0107 | Thành phần Q6 | thành phần | phụ | 24 | 10/24 = 41,7% | 79,2% | -37,5 | 0,7452 | không | runs/muse02/J0107/NHAN_DINH_TRUOC.csv; runs/muse02/J0107/CHAM_DIEM.md |
| J0107 | Thành phần Q7 | thành phần | phụ | 24 | 17/24 = 70,8% | 83,3% | -12,5 | 0,6312 | không | runs/muse02/J0107/NHAN_DINH_TRUOC.csv; runs/muse02/J0107/CHAM_DIEM.md |
| J0107 | Thành phần Q8 | thành phần | phụ | 24 | 12/24 = 50,0% | 70,8% | -20,8 | 0,9481 | không | runs/muse02/J0107/NHAN_DINH_TRUOC.csv; runs/muse02/J0107/CHAM_DIEM.md |
| J0108 | Chấm lại nhị phân J0084 — tổng mệnh đề | chấm lại | phụ | 15 | 49/74 = 66,2% | 46,9% | 19,3 | 0,001 | có | runs/muse02/J0108/ANH_XA_NHAN_DINH.csv |
| J0108 | Chấm lại J0084 — mệnh đề ứng kỳ (thọ + biến cố) | thành phần | phụ | 15 | 25/30 = 83,3% | không có |  | 0,001 | không | runs/muse02/J0108/ANH_XA_NHAN_DINH.csv |
| J0108 | Chấm lại J0084 — mệnh đề phi ứng kỳ | thành phần | phụ | 15 | 24/44 = 54,5% | không có |  | 0,22 | không | runs/muse02/J0108/ANH_XA_NHAN_DINH.csv |
| J0108 | Chấm lại nhị phân J0085 — hồi tố | chấm lại | phụ | 17 | 72/84 = 85,7% | 54,2% | 31,5 | 0,001 | có | runs/muse02/J0108/ANH_XA_NHAN_DINH.csv |
| J0108 | Nhóm đối chứng 12 học giả — Q1–Q8 | chính | chính | 12 | 57/95 = 60,0% | 78,9% | -18,9 | 0,549 | không | runs/muse02/J0108/DOI_CHUNG.csv |
| J0113 | Gộp 4 câu nhị phân | chính | chính | 24 | 51/96 = 53,1% | 61,5% | -8,3 | 0,125 | không | runs/muse05/J0113/NHAN_DINH_TRUOC.csv; runs/muse05/J0113/CHAM_DIEM.md |
| J0117 | Gộp U1–U4 (tiêu chí chính) | chính | chính | 27 | 20/92 = 21,7% | 15,8% | 5,9 | 0,0759 | không | runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv |
| J0117 | U1 tuổi mất | thành phần | phụ | 27 | 2/27 = 7,4% | 15,4% | -8,0 | 0,9411 | không | runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv |
| J0117 | U2 biến cố lớn bất lợi | thành phần | phụ | 27 | 9/27 = 33,3% | 10,5% | 22,8 | 0,001 | có | runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv |
| J0117 | U3 biến cố hôn nhân | thành phần | phụ | 27 | 2/11 = 18,2% | 19,2% | -1,0 | 0,6853 | không | runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv |
| J0117 | U4 đỉnh nghề | thành phần | phụ | 27 | 7/27 = 25,9% | 20,2% | 5,7 | 0,2827 | không | runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv |
| J0117 | U2 loại biến cố biên giới/nguồn yếu | độ nhạy | phụ | 27 | 7/27 = 25,9% | 9,0% | 17,0 | 0,008 | có | runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv |
| J0117 | F1 mất trước 70 | thành phần | phụ | 27 | 9/27 = 33,3% | 59,3% | -25,9 | 0,9924 | không | runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv |
| J0117 | F2 từng ly hôn | thành phần | phụ | 27 | 10/25 = 40,0% | 92,0% | -52,0 | 0,8416 | không | runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv |
| J0118 | H1 R ≥ 0,55 → lãnh đạo tối cao | chính | đồng chính | 112 | 62/112 = 55,4% | 80,4% | -25,0 | 0,3687 | không | runs/muse02/J0118/CHI_SO_TRUOC.csv; runs/muse02/J0118/KET_QUA_THAT.csv |
| J0118 | H2 chế thân → mất trước 60 | chính | đồng chính | 112 | 58/112 = 51,8% | 65,2% | -13,4 | 0,677 | không | runs/muse02/J0118/CHI_SO_TRUOC.csv; runs/muse02/J0118/KET_QUA_THAT.csv |
| J0118 | H3 R ≥ 0,55 → tài lớn | chính | đồng chính | 112 | 60/112 = 53,6% | 71,4% | -17,9 | 0,4649 | không | runs/muse02/J0118/CHI_SO_TRUOC.csv; runs/muse02/J0118/KET_QUA_THAT.csv |
| J0123 | Gộp cửa sổ H1/H2/L1/L2 | chính | chính | 24 | 14/94 = 14,9% | 15,9% | -1,0 | 0,6721 | không | runs/muse05/J0123/NHAN_DINH_TRUOC.csv; runs/muse05/J0123/SU_KIEN.csv |
| J0123 | H1 cưới trong cửa sổ 8 năm | thành phần | phụ | 24 | 1/24 = 4,2% | 5,4% | -1,3 | 0,7741 | không | runs/muse05/J0123/NHAN_DINH_TRUOC.csv; runs/muse05/J0123/SU_KIEN.csv |
| J0123 | H2 tan vỡ hôn nhân | thành phần | phụ | 24 | 3/24 = 12,5% | 15,4% | -2,9 | 0,8735 | không | runs/muse05/J0123/NHAN_DINH_TRUOC.csv; runs/muse05/J0123/SU_KIEN.csv |
| J0123 | L1 cha mất cửa sổ 15 năm | thành phần | phụ | 24 | 5/24 = 20,8% | 22,5% | -1,6 | 0,6693 | không | runs/muse05/J0123/NHAN_DINH_TRUOC.csv; runs/muse05/J0123/SU_KIEN.csv |
| J0123 | L2 mẹ mất | thành phần | phụ | 24 | 5/22 = 22,7% | 20,8% | 2,0 | 0,4991 | không | runs/muse05/J0123/NHAN_DINH_TRUOC.csv; runs/muse05/J0123/SU_KIEN.csv |
| J0123 | Hai câu cố định gộp (cưới trước 30, tan vỡ hôn nhân theo SU_KIEN.csv) | thành phần | phụ | 24 | 29/48 = 60,4% | 79,2% | -18,8 | 0,7494 | không | runs/muse05/J0123/NHAN_DINH_TRUOC.csv; runs/muse05/J0123/SU_KIEN.csv |
| J0132 | U2 chính — cửa sổ trung vị ba nhóm | chính | chính | 30 | 11/30 = 36,7% | 22,8% | 13,9 | 0,039 | có | runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv |
| J0132 | U2 loại biến cố biên giới | độ nhạy | phụ | 30 | 7/30 = 23,3% | 17,2% | 6,1 | 0,2268 | không | runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv |
| J0132 | U2 dịch cửa sổ -2 năm | độ nhạy | phụ | 30 | 11/30 = 36,7% | 23,2% | 13,4 | 0,0509 | không | runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv |
| J0132 | U2 dịch cửa sổ +2 năm | độ nhạy | phụ | 30 | 10/30 = 33,3% | 23,8% | 9,5 | 0,1249 | không | runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv |
| J0132 | U2 nhóm luận 1 đơn lẻ | thành phần | phụ | 30 | 10/30 = 33,3% | không có |  | 0,1528 | không | runs/muse02/J0132/TY_LE.md |
| J0132 | U2 nhóm luận 2 đơn lẻ | thành phần | phụ | 30 | 8/30 = 26,7% | không có |  | 0,1918 | không | runs/muse02/J0132/TY_LE.md |
| J0132 | U2 nhóm luận 3 đơn lẻ | thành phần | phụ | 30 | 9/30 = 30,0% | không có |  | 0,1768 | không | runs/muse02/J0132/TY_LE.md |
| J0132 | U1 tuổi mất (tham khảo) | thành phần | phụ | 30 | 6/30 = 20,0% | 12,9% | 7,1 | 0,1568 | không | runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv |
| J0132 | U4 đỉnh nghề (tham khảo) | thành phần | phụ | 30 | 3/30 = 10,0% | 19,7% | -9,7 | 0,964 | không | runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv |
| J0132 | U2 gộp J0117 + J0132 (57 người) | phụ | phụ | 57 | 20/57 = 35,1% | 17,0% | 18,1 | 0,001 | có | runs/muse02/J0117/NHAN_DINH_TRUOC.csv; runs/muse02/J0117/SU_KIEN.csv; runs/muse02/J0132/NHAN_DINH_TRUOC.csv; runs/muse02/J0132/SU_KIEN.csv |
| J0132 | U2 gộp loại biến cố biên giới | phụ | phụ | 57 | 14/57 = 24,6% | 13,6% | 11,0 | 0,006 | có | runs/muse02/J0117/SU_KIEN.csv; runs/muse02/J0132/SU_KIEN.csv |

## Chi tiết Manh Phái (Tử Bình đảng thế)

| Job | Bộ phân tích | Mức | Vai trò | Ca | Trúng | Nền | Chênh (điểm %) | p | Vượt nền thống kê | Nguồn chi tiết |
|---|---|---|---|---:|---|---:|---:|---:|---|---|
| J0124 | Chỉ số đảng thế đại vận — ngưỡng thuận ≥ 0 | chính | chính | 24 | 84/155 = 54,2% | 61,9% | -7,7 | 0,2711 | không | runs/muse05/J0124/DAI_VAN.csv; runs/muse05/J0124/NHAN_DINH_TRUOC.csv |
| J0124 | Cặp trong cùng người: chỉ số cao hơn là vận thuận | phụ | phụ | 24 | 120/213 = 56,3% | 50,0% | 6,3 | không có | chưa đủ | runs/muse05/J0124/DAI_VAN.csv |

## Chi tiết Kỳ Môn

| Job | Bộ phân tích | Mức | Vai trò | Ca | Trúng | Nền | Chênh (điểm %) | p | Vượt nền thống kê | Nguồn chi tiết |
|---|---|---|---|---:|---|---:|---:|---:|---|---|
| J0082 | Bàn chuyển bàn cơ học — ca đoán được | chính | chính | 22 | 11/16 = 68,8% | 63,6% | 5,1 | 0,2942 | không | runs/muse01/J0082/CHAM_DIEM.md; runs/muse01/J0082/SU_KIEN.csv |
| J0083 | Rubric điểm hung ngưỡng ≥2 | chính | chính | 28 | 11/28 = 39,3% | 75,0% | -35,7 | 0,6924 | không | runs/muse05/J0083/CHAM_DIEM.md; runs/muse05/J0083/SU_KIEN.csv |
| J0083 | Rubric điểm hung ngưỡng ≥1 | độ nhạy | phụ | 28 | 15/28 = 53,6% | 75,0% | -21,4 | 0,4895 | không | runs/muse05/J0083/CHAM_DIEM.md; runs/muse05/J0083/SU_KIEN.csv |
| J0083 | Rubric điểm hung ngưỡng ≥0 | độ nhạy | phụ | 28 | 19/28 = 67,9% | 75,0% | -7,1 | 0,712 | không | runs/muse05/J0083/CHAM_DIEM.md; runs/muse05/J0083/SU_KIEN.csv |
| J0083 | Rubric điểm hung ngưỡng ≥3 | độ nhạy | phụ | 28 | 8/28 = 28,6% | 75,0% | -46,4 | 0,8532 | không | runs/muse05/J0083/CHAM_DIEM.md; runs/muse05/J0083/SU_KIEN.csv |
| J0106 | Nhánh A can năm — 4 câu nhị phân | chính | chính | 22 | 45/88 = 51,1% | 63,6% | -12,5 | 0,8797 | không | runs/muse01/J0106/NHAN_DINH_TRUOC.csv; runs/muse01/J0106/CA.md |
| J0106 | Nhánh B can ngày — 4 câu nhị phân | chính | chính | 22 | 40/88 = 45,5% | 63,6% | -18,2 | 0,9908 | không | runs/muse01/J0106/NHAN_DINH_TRUOC.csv; runs/muse01/J0106/CA.md |
| J0112 | Phân biệt sự kiện/đối chứng — Sách bổ | chính | đồng chính | 40 | AUC 0,599 | 50,0% | 9,9 | 0,1383 | không | runs/muse04/J0112/CHAM_DIEM.md; runs/muse04/J0112/THOI_DIEM.csv |
| J0112 | Phân biệt sự kiện/đối chứng — Siêu thần tiếp khí | đồng chính | đồng chính | 40 | AUC 0,480 | 50,0% | -2,0 | 0,5902 | không | runs/muse04/J0112/CHAM_DIEM.md; runs/muse04/J0112/THOI_DIEM.csv |
| J0119 | Nhánh A can năm — 5 câu | chính | chính | 24 | 65/120 = 54,2% | 80,0% | -25,8 | 0,6848 | không | runs/muse03/J0119/NHAN_DINH_TRUOC.csv; runs/muse03/J0119/NHAN_VAT.csv |
| J0119 | Nhánh B can ngày — 5 câu | chính | chính | 24 | 74/120 = 61,7% | 80,0% | -18,3 | 0,0943 | không | runs/muse03/J0119/NHAN_DINH_TRUOC.csv; runs/muse03/J0119/NHAN_VAT.csv |
| J0122 | Phân biệt sự kiện/đối chứng — Sách bổ | chính | đồng chính | 80 | AUC 0,527 | 50,0% | 2,7 | 0,3512 | không | runs/muse04/J0122/DIEM_TRUOC.csv; runs/muse04/J0122/THOI_DIEM.csv |
| J0122 | Phân biệt sự kiện/đối chứng — Siêu thần tiếp khí (xấp xỉ) | đồng chính | đồng chính | 80 | AUC 0,473 | 50,0% | -2,7 | 0,6738 | không | runs/muse04/J0122/DIEM_TRUOC.csv; runs/muse04/J0122/THOI_DIEM.csv |

## Chi tiết Vedic

| Job | Bộ phân tích | Mức | Vai trò | Ca | Trúng | Nền | Chênh (điểm %) | p | Vượt nền thống kê | Nguồn chi tiết |
|---|---|---|---|---:|---|---:|---:|---:|---|---|
| J0086 | 75 nhận định — khớp hẳn | chính | chính | 15 | 58/75 = 77,3% | không có |  | không có | chưa đủ | runs/muse04/J0086/CHAM_DIEM.md; runs/muse04/J0086/CA.md |
| J0086 | 75 nhận định — điểm nhãn (khớp + 0,5×một phần) | phụ | phụ | 15 | 88,7% | không có |  | không có | chưa đủ | runs/muse04/J0086/CHAM_DIEM.md |
| J0109 | Gộp 5 câu nhị phân | chính | chính | 24 | 59/120 = 49,2% | 71,7% | -22,5 | 0,8934 | không | runs/muse03/J0109/NHAN_DINH_TRUOC.csv; runs/muse03/J0109/CA.md |
| J0111 | Chấm lại cơ học 23 người — gộp 5 câu | chính | chính | 23 | 53/114 = 46,5% | 57,9% | -11,4 | 0,6997 | không | runs/muse04/J0111/NHAN_DINH_TRUOC.csv; runs/muse04/J0111/ANH_XA_NHAN_DINH.csv |
| J0121 | Gộp cửa sổ ứng kỳ V1–V4 | chính | chính | 24 | 12/89 = 13,5% | 16,7% | -3,2 | 0,897 | không | runs/muse04/J0121/NHAN_DINH_TRUOC.csv; runs/muse04/J0121/SU_KIEN.csv |
| J0121 | V1 cưới | thành phần | phụ | 24 | 5/17 = 29,4% | 17,9% | 11,6 | 0,8633 | không | runs/muse04/J0121/NHAN_DINH_TRUOC.csv; runs/muse04/J0121/SU_KIEN.csv |
| J0121 | V2 biến cố | thành phần | phụ | 24 | 2/24 = 8,3% | 10,0% | -1,7 | 0,8052 | không | runs/muse04/J0121/NHAN_DINH_TRUOC.csv; runs/muse04/J0121/SU_KIEN.csv |
| J0121 | V3 đỉnh nghề | thành phần | phụ | 24 | 3/24 = 12,5% | 13,9% | -1,4 | 0,826 | không | runs/muse04/J0121/NHAN_DINH_TRUOC.csv; runs/muse04/J0121/SU_KIEN.csv |
| J0121 | V4 tuổi mất | thành phần | phụ | 24 | 2/24 = 8,3% | 24,4% | -16,1 | 0,823 | không | runs/muse04/J0121/NHAN_DINH_TRUOC.csv; runs/muse04/J0121/SU_KIEN.csv |
| J0121 | F1 thọ trên 70 | thành phần | phụ | 24 | 10/24 = 41,7% | 62,5% | -20,8 | 0,8813 | không | runs/muse04/J0121/NHAN_DINH_TRUOC.csv; runs/muse04/J0121/SU_KIEN.csv |
| J0121 | F2 hôn nhân bền | thành phần | phụ | 24 | 16/24 = 66,7% | 62,5% | 4,2 | 0,2091 | không | runs/muse04/J0121/NHAN_DINH_TRUOC.csv; runs/muse04/J0121/SU_KIEN.csv |
| J0136 | Gộp V1–V4 (Chandra Lahiri, không Lagna) | chính | chính | 30 | 61/120 = 50,8% | 75,0% | -24,2 | 0,892 | không | runs/muse05/J0136/NHAN_DINH_TRUOC.csv; runs/muse05/J0136/SU_KIEN.csv |
| J0136 | V1 mất trước 60 | thành phần | phụ | 30 | 15/30 = 50,0% | 60,0% | -10,0 | 0,8047 | không | runs/muse05/J0136/NHAN_DINH_TRUOC.csv; runs/muse05/J0136/SU_KIEN.csv |
| J0136 | V2 từng kết hôn | thành phần | phụ | 30 | 23/30 = 76,7% | 83,3% | -6,7 | 0,5394 | không | runs/muse05/J0136/NHAN_DINH_TRUOC.csv; runs/muse05/J0136/SU_KIEN.csv |
| J0136 | V3 biến cố 30–60 | thành phần | phụ | 30 | 6/30 = 20,0% | 90,0% | -70,0 | 0,9928 | không | runs/muse05/J0136/NHAN_DINH_TRUOC.csv; runs/muse05/J0136/SU_KIEN.csv |
| J0136 | V4 đỉnh cao sau 40 | thành phần | phụ | 30 | 17/30 = 56,7% | 66,7% | -10,0 | 0,7715 | không | runs/muse05/J0136/NHAN_DINH_TRUOC.csv; runs/muse05/J0136/SU_KIEN.csv |

## Đối chiếu với bảng J0137 (`runs/muse05/J0137/BANG_SO_LIEU.csv`)

Bảng J0137 có 61 dòng thành phần và khớp về danh sách bộ với 21 đầu vào của J0138. J0138 giữ lại phần lớn số liệu của J0137 sau khi tính lại, nhưng sửa các điểm sau:
- **J0119**: J0137 ghi `so_ca_hoac_nguoi=120`; 120 là số nhận định mỗi nhánh (24 người × 5 câu), không phải số người. J0138 ghi số ca = 24.
- **J0117 gộp U**: J0137 ghi vượt nền, nhưng tiêu chí đăng ký của J0117 đòi p < 0,05 và p gốc là 0,0549 (tính lại 20000 lần: 0,0764), nên gộp U **không** vượt nền thống kê. J0138 sửa cờ này thành không đạt.
- **Vượt nền danh nghĩa**: nhiều dòng J0137 ghi vượt nền chỉ vì tỷ lệ cao hơn nền mà p ≥ 0,05 (ví dụ J0112 sách bổ, J0121 V1, J0117 U4). J0138 tách rõ vượt nền danh nghĩa khỏi vượt nền thống kê; chỉ loại thứ hai mới tính cho G1.
- **J0122 siêu thần**: TY_LE.md ghi p = 0,656 còn TU_KIEM.md ghi 0,665; tính lại AUC cho p = 0,6738. Cả ba đều xa ngưỡng 0,05 nên kết luận không đổi, nhưng con số trong TU_KIEM.md của J0122 không khớp TY_LE.md của chính nó.
- **J0121 F2**: SU_KIEN.csv có 9/24 người `hon_nhan_ben=1` nên nền đa số tính lại là 62,5%; TY_LE.md ghi 8/24 và nền 66,7%. J0138 ghi cả hai.
- **J0123 câu cố định**: tính lại từ SU_KIEN.csv cho 29/48 = 60,4% (nền tan vỡ hôn nhân 79,2%); TY_LE.md báo 66,7% với nền ly hôn 91,7%. SU_KIEN.csv ghi tuổi tan vỡ hôn nhân gồm cả góa và không phân biệt ly hôn pháp lý, nên con số ly hôn của TY_LE.md không tái lập được từ file chi tiết đã nộp.
- **J0132 U2**: p = 0,0390 của J0132 tái lập đúng với 1000 lần hoán vị seed 20261219; tính lại 100000 lần cho p ≈ 0,0495. Kết quả đạt tiêu chí đăng ký nhưng sát ngưỡng đến mức sai số Monte Carlo của phép hoán vị gốc cũng là một phần của độ mong manh.

## Số không tính lại được từ file đã nộp

- Cửa sổ từng nhóm luận của J0132 không nằm trong `NHAN_DINH_TRUOC.csv` đã nộp (file chỉ chứa cửa sổ trung vị chính thức), nên tỷ lệ và p theo nhóm lấy từ `runs/muse02/J0132/TY_LE.md` và ghi rõ là không kiểm chứng độc lập được.
- Nền chéo và p của các mệnh đề ánh xạ J0108 lấy từ `runs/muse02/J0108/TY_LE_NEN.md` vì `ANH_XA_NHAN_DINH.csv` không chứa bảng sự kiện chéo đầy đủ; tử số và mẫu số trúng được đếm lại trực tiếp từ CSV.
- Các bộ gốc không tính nền (J0084, J0085, J0086 ở dạng gốc) được ghi nền là không có; nền của chúng chỉ xuất hiện qua chấm lại J0108/J0111 và được trình bày ở dòng chấm lại tương ứng.
