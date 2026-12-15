# J0084 — Thông tin nguồn

## 1. Đề bài và khung quy tắc

- Đề bài: jobs/J0084_muse02.md trong kho muse-inbox (nghiệm lý ca thật Manh Phái, chính trị/quân sự).
- 16 quy tắc chuẩn Manh Phái của đề bài và quy trình luận tại runs/muse02/J0009/QUY_TRINH_LUAN.md (tổng hợp liên sách, 887 ca) là khung luận đoán.
- Bộ ca nền: J0009 (BO_CA.md 887 ca duy nhất) và các job nguồn J0004–J0008, J0024–J0026, J0052, J0054–J0056 trên kho thebrainago/muse.

## 2. Nguồn ngày/giờ sinh từng nhân vật

URL đầy đủ nằm trong NHAN_VAT.csv (cột nguon_ngay_sinh_url, nguon_tieu_su_url). Tóm tắt căn cứ chốt:

- NV01 Hồ Chí Minh, 19/5/1890, Hoàng Trù/Kim Liên: Đề cương Ban Tuyên giáo qua Bảo tàng Hồ Chí Minh. Giờ không rõ (Rodden X). Năm tự khai 1891/1892/1894/1895 ghi trong KHOANG_TRONG.md.
- NV02 Võ Nguyên Giáp, 25/8/1911 (= 2/7 Tân Hợi), An Xá/Lệ Thủy: Báo Chính phủ; gia đình xác nhận không có lá số tử vi nên không có giờ. Biến năm 1910/1912 ghi trong KHOANG_TRONG.md.
- NV03 Phan Bội Châu, 26/12/1867 (= 1/12 Đinh Mão), Sa Nam/Nam Đàn: Từ điển Nhân vật lịch sử Việt Nam qua Văn hóa Nghệ An; UBND tỉnh Nghệ An. Giờ không rõ.
- NV04 Phan Châu Trinh, 9/9/1872, Tây Lộc/Quảng Nam: ngày tự khai trong hồ sơ nhập tịch Pháp 1924; năm 1872 chắc, ngày/tháng độ tin cậy thấp. Giờ không rõ.
- NV05 Tôn Trung Sơn, 12/11/1866, Thúy Hanh/Hương Sơn: Britannica. Giờ Dần từ bát tự đính hôn do Lư Mộ Trinh giữ (Ngô Tương Tương, tiểu sử Tôn Trung Sơn, tr.18); Rodden C 04:00 khớp khung.
- NV06 Tưởng Giới Thạch, 31/10/1887, Khê Khẩu/Phụng Hóa: Britannica. Giờ Ngọ từ truyền thống mệnh lý Thiên Lý Mệnh Cảo, độ tin cậy vừa–thấp.
- NV07 Mao Trạch Đông, 26/12/1893, Thiều Sơn: Britannica. Giờ Thìn từ gia phả họ Mao trích dẫn thứ cấp (Rodden C); quy đổi 1/2/1894 của một tác giả Bát tự bị loại bỏ.
- NV08 Đặng Tiểu Bình, 22/8/1904, Bài Phường/Quảng An: Britannica. Giờ xung đột nguồn, dùng 3 trụ.
- NV09 Napoleon, 15/8/1769, Ajaccio: Britannica. Giờ ~11:00 LMT rating C, biên Tỵ/Ngọ; luận chính 3 trụ.
- NV10 Lincoln, 12/2/1809, Sinking Spring Farm/Kentucky: Britannica. Truyền khẩu bình minh (06:54 là quy ước), luận 3 trụ.
- NV11 Churchill, 30/11/1874 01:30, Blenheim: thư của cha viết cùng ngày; ODNB (doi:10.1093/ref:odnb/32413), Rodden A.
- NV12 de Gaulle, 22/11/1890 04:00, Lille: giấy khai sinh Pháp (Rodden AA), giờ có thể làm tròn khi đăng ký.
- NV13 M. Gandhi, 2/10/1869, Porbandar: Britannica. Giờ ước lượng chiêm tinh 07:08–07:56 LMT, mọi ứng viên trong giờ Thìn.
- NV14 Indira Gandhi, 19/11/1917 23:11 IST, Anand Bhavan/Allahabad: ghi chép ghati của thư ký riêng qua Jansky (Rodden A); giờ cạnh tranh 23:39 cùng giờ Tý.
- NV15 Mandela, 18/7/1918, Mvezo: Nelson Mandela Foundation. Giờ không rõ; 14:54 lưu hành bị xếp DD nên loại bỏ.

## 3. Nguồn tiểu sử đối chiếu

Mỗi sự kiện chấm điểm kèm URL trong CHAM_DIEM.md. Nguồn chính: Britannica, trang chính phủ/bảo tàng (Bảo tàng Hồ Chí Minh, Báo Chính phủ, Nelson Mandela Foundation, Nobel Prize, Élysée, PMO Ấn Độ, Mani Bhavan), Wikipedia kèm nguồn dẫn cho chi tiết gia đình/hôn nhân. Không dùng trang lá số chiêm tinh làm nguồn sự kiện đời; Astro-Databank chỉ dùng cho phân tầng giờ sinh.

## 4. Công cụ lập lá số

lunar_python (sect=1, đổi ngày 23:00), năm/tháng theo tiết khí, đại vận theo âm dương năm can + giới. Tứ trụ và đại vận từng ca in trong CA.md; biến nhạy (năm tranh cãi, giờ biên) tính kèm và ghi trong KHOANG_TRONG.md.

## 5. Quy trình chống thiên lệch

Ba nhóm kiểm chứng dữ liệu sinh, ba người luận đoán mù (không tra tiểu sử, không dùng web, không suy đoán danh tính, cam kết ghi trong file luận đoán đóng băng 2026-12-16 01:04–01:06 +07), ba người chấm độc lập theo điều kiện phủ định đã ghi. Nhận định gốc không sửa sau khi chấm; mọi sửa đổi dữ liệu trước đóng băng (đính chính trụ NV09–NV15) đều ghi nhận trong NOTES.md.
