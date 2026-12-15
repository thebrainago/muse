# J0108 — Chấm lại J0084 và J0085 bằng mệnh đề nhị phân

## 1. Ánh xạ

ANH_XA_NHAN_DINH.csv chứa 170 mệnh đề: 75 từ J0084 (luận đoán mù) và 95 từ J0085 (54 nhận định đánh số phần 1 + 41 khẳng định trích từ luận hồi tố phần 2). Mỗi mệnh đề giữ ý gốc, đổi khoảng năm dự đoán thành cửa sổ tuổi tròn (tuổi = năm − năm sinh), phân loại vào 10 loại câu (QUAN_DINH_CUA_SO, QUAN_CAP, TAI_LON, NGHE_CHINH, HON_NHAN_CUA_SO, HON_NHAN_BIEN_CO, CHA_MAT, ME_MAT, BIEN_CO_CUA_SO, THO_CUA_SO, HOC_LICH, KHAC) và mã chấm máy đọc được. Nhận định hợp thành chọn mệnh đề chính mà điều kiện phủ định gốc trực tiếp kiểm tra; mệnh đề phụ bị bỏ ghi trong ghi chú ánh xạ của từng bộ ca.

Kiểm tra độ trung thực ánh xạ trên 25 nhận định J0084 truy được mức chấm gốc từ bảng máy đọc: chấm gốc Trúng → nhị phân đúng 7/7; Trượt → sai 5/6; Trúng một phần → đúng 7, sai 4, không kiểm được 1. Ánh xạ không lật kết quả gốc.

## 2. Bảng sự kiện và chấm

Bảng sự kiện 32 nhân vật (tuổi cưới đầu, ly hôn, tuổi khi cha/mẹ mất, tuổi mất, lãnh đạo quốc gia, tuổi đỉnh quyền, vị thế đỉnh nghề, tài lớn, nhóm nghề, tuổi biến cố lớn, học cao) lập từ CHAM_DIEM.md của J0084, CA.md của J0085 và tra cứu bổ sung có URL; trường không xác định để trống kèm lý do (10 trường trống ở nhóm J0085 NV06–NV17, chủ yếu năm mất cha/mẹ không ghi nhận chắc chắn). Tuổi tính theo hiệu số năm, có thể lệch 1 so với tuổi tròn khi sự kiện trước sinh nhật; các ca lệch biên ghi trong bảng sự kiện.

Chấm nhị phân: mệnh đề đúng khi sự kiện khớp cửa sổ/mốc của mệnh đề trên chính tiểu sử nhân vật; 158/170 mệnh đề chấm được, 12 mệnh đề không chấm chéo được (tính cách thuần túy và sự kiện thiếu dữ kiện) loại khỏi mẫu số.

## 3. Kết quả chấm lại

| Bộ ca | Chấm được | Đúng | Tỷ lệ | Ghi chú |
|---|---|---|---|---|
| J0084 | 74 | 49 | 66,2% | Thang gốc: trúng 18, một phần 42, trượt 15 trên 75; nhị phân nằm giữa thang chặt và thang mở rộng |
| J0085 phần 1 (9 người đã chấm gốc) | 45 | 37 | 82,2% | Thang gốc: trúng 34, một phần 17, không đặc hiệu 3, trượt 0 trên 54 — thang gốc không có trượt là dấu hiệu hồi tố |
| J0085 phần 2 (8 người chưa chấm gốc) | 39 | 35 | 89,7% | Khẳng định trích từ luận viết sau khi biết kết cục |
| Gộp | 158 | 121 | 76,6% | Nền và hoán vị trong TY_LE_NEN.md |

## 4. Điểm cần lưu ý khi đọc

- Mệnh đề J0085 phần 2 trích từ văn luận hồi tố nên tỷ lệ đúng cao theo cấu trúc; không dùng làm bằng chứng dự báo.
- Định nghĩa tài lớn thống nhất: tài sản/thu nhập hàng đầu xã hội thuộc cá nhân; gây quỹ tổ chức và nguồn lực gắn ngôi vị ghi riêng. Ca biên: Napoleon (tài gắn ngôi vị), Thatcher (ngưỡng đa triệu), Monroe (thu nhập đỉnh nghề nhưng di sản nhỏ).
- Tuổi đỉnh quyền lấy tuổi lần đầu đạt tầng vị thế cao nhất bền vững; mốc thay thế theo đỉnh danh tiếng ghi trong bảng sự kiện để chạy độ nhạy.
- J0084 NV01 hôn nhân 1926 theo nguồn học thuật, chính thống chưa thừa nhận: tuổi cưới đầu ghi 36 kèm cảnh báo; đổi sang chưa từng cưới sẽ đổi 1 mệnh đề HON_NHAN_CUA_SO.
- Bill Gates còn sống: mệnh đề thọ không chấm được, loại khỏi mẫu số.
