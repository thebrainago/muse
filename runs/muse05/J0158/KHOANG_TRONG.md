# KHOANG_TRONG — J0158

## Vì sao partial
- Khung mẫu hiện có n=213 (<400 theo đề), chỉ 181 ca có `utc_datetime`, nhãn `giau_lon` chỉ 40 dương/40 âm nên test chỉ 20/20 (đề đòi ≥25/25 mỗi split và ≥50/50 toàn mẫu cho từng bài toán).
- Bài toán `lanh_dao` trống toàn bộ; `nghe_thuat` và `ly_hon` chưa thu thập. Do đó 7 trong 10 giả thuyết gợi ý của đề không kiểm được và không được đăng ký thay thế bằng nhãn khác.
- Chỉ 3 giả thuyết được đăng ký trước và kiểm trên test khóa; mọi kết luận dưới đây chỉ áp cho bài toán `giau_lon` trên khung này.

## Hạn chế suy luận
- Test n=40 có nhãn: độ chính xác thấp, khoảng Wilson rất rộng; một luật "trượt cổng" ở đây không chứng minh luật sai trong dân số chung, chỉ chứng minh không đủ bằng chứng trên mẫu này.
- Nhãn `giau_lon` âm (40 ca đối chứng) là "không có dấu hiệu giàu lớn" theo khung J0152, không phải đo tài sản trực tiếp; nhãn dương là tỷ phú/doanh nhân lớn có nguồn.
- Ablation xáo ngày sinh hoán vị hàng đặc trưng (tương đương hoán vị `utc_datetime` vì lá số chỉ phụ thuộc thời điểm sinh) thay vì tính lại lá số cho từng lần xáo — tương đương toán học, ghi ở ABLATION.md.
- HD07 có Fisher p=0,0479 và xáo ngày 3,8% nhưng q_BH=0,1438, Wilson_lo 0,425 < nền 0,500 và precision 61,5% < 70% — không đạt cổng; không được diễn giải là "gần đạt" để thăng hạng.
- Chưa kiểm nhánh Authority Sacral/Self-Projected/Mental của engine bằng lá số tham chiếu (J0157 đã ghi); các giả thuyết lượt này chỉ dùng trung tâm/kênh.

## Việc còn lại để làm lại cho đủ chuẩn
- Dựng khung n≥400 hạng AA/A có tọa độ+múi giờ ≥95%, thu thập đủ 4 nhãn với ≥50/50 mỗi bài toán và URL nguồn từng nhãn, rồi đăng ký lại toàn bộ ≤10 giả thuyết trước khi xem kết cục.
