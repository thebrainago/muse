# J0154 — DE_XUAT_TIEP (muse05): bước tiếp theo cụ thể

Mỗi đề xuất ghi: giả thuyết, dữ liệu cần, cỡ mẫu tối thiểu, tiêu chí đạt.
Thứ tự ưu tiên giảm dần. Tất cả đều phải đăng ký trước và khóa luật như J0153.

## 1. Bổ sung bộ mẫu lên n≥400 rồi kiểm lại nguyên 10 luật MP01–MP10 (ưu tiên cao nhất)

- Giả thuyết: 10 luật đợt 2 chưa bị bác bỏ dứt khoát vì mẫu test theo bài quá
  nhỏ (42/9/42/67); với mẫu đủ lớn, luật thật (nếu có) sẽ hiện lift ổn định.
- Dữ liệu cần: mở rộng khung AA/A từ 213 lên ≥400 ca, ưu tiên bổ sung lớp
  hiếm: hon_nhan dương (hiện 16), tai_tieng dương (hiện 10), và ca có tọa độ
  nơi sinh để đủ Chân Thái Dương Thời ≥95%. Đồng thời bổ sung cột trụ giờ
  đồng hồ cho 32 ca đang trống (không cần tọa độ). Nguồn: Astro-Databank
  hạng AA/A qua kênh hợp lệ (đợt J0152 bị Cloudflare chặn harvest — cần lối
  lấy dữ liệu được phép, không vòng bảo vệ).
- Cỡ mẫu tối thiểu: n_test ≥200 cho bài giau_lon và tho; mỗi lớp của
  hon_nhan/tai_tieng ≥30 ca có nhãn ở test.
- Tiêu chí đạt: giữ nguyên 4 điều kiện nghiêm của J0153 (precision ≥70%,
  n_fired ≥15, Wilson dưới > nền, q<0,05 trên ≤10 phép kiểm). Luật không đổi
  định nghĩa; đổi luật = đăng ký mới và tính thêm phép kiểm.

## 2. Kiểm định riêng MP01 (Tài Khố mở ở Chủ) trên mẫu mới hoàn toàn

- Giả thuyết: Tài Khố (財庫) khai đúng cách ở Chủ (主) làm tăng khả năng giàu
  lớn; đợt 2 cho lift test +14,8pp nhưng chỉ 5 ca bắn.
- Dữ liệu cần: tập ca mới chưa dùng trong J0152/J0153 (tránh tái sử dụng
  test đã xem), nhãn giau_lon như J0146, đủ Chân Thái Dương Thời.
- Cỡ mẫu tối thiểu: đủ để luật bắn ≥30 ca trên test mới (ước lượng từ tỷ lệ
  bắn 5/42 ≈ 12% → cần test ≥250 ca có nhãn giau_lon).
- Tiêu chí đạt: như mục 1, nhưng chỉ 1 phép kiểm chính duy nhất (không cần
  FDR nhiều luật); vẫn báo cáo Wilson và p hoán vị 10.000 lần.

## 3. Thêm lớp ứng kỳ Đại Vận / Lưu Niên (大運/流年)

- Giả thuyết: cùng lá số, sự kiện (tai nạn, ly hôn, phá sản) tập trung ở các
  năm Đại Vận/Lưu Niên chạm vào cấu trúc Tác Công đã có trong lá số gốc —
  phần đợt 1 mới chạm ở J0147 câu B (âm tính: hit 21,2% < nền 31,3%).
- Dữ liệu cần: engine bổ sung tuổi khởi vận theo tiết lệnh (âm nam/dương nữ
  thuận/nghịch như quy ước sách phải chọn và ghi rõ), năm sự kiện chính xác
  cho ≥200 sự kiện thuộc ít nhất 2 loại sự kiện; nền so sánh = năm ngẫu nhiên
  trong đời như J0147.
- Cỡ mẫu tối thiểu: ≥200 sự kiện có năm; precision ứng kỳ ≥70% ở độ phủ
  ≤20% số năm trong đời, p hoán vị (xáo năm trong đời từng người) <0,01 sau
  hiệu chỉnh số luật ứng kỳ đăng ký trước (≤5 ứng viên).

## 4. Rút luật riêng theo từng quyển sách gốc, đăng ký theo quyển

- Giả thuyết: mỗi quyển Manh Phái cổ điển có hệ luật riêng; trộn chung như
  đợt 2 làm loãng tín hiệu và khó truy nguồn khi đúng/sai.
- Dữ liệu cần: đọc có đối chiếu trang 26 quyển trong mục lục
  `scribd/SCRIBD_60_BOOKS_INDEX.md` (theo bản hợp lệ chủ việc cung cấp),
  mỗi quyển tối đa 3 luật dịch được thành code qua engine v2 (hoặc engine
  mở rộng có ghi quy ước). Kiểm trên mẫu chung mục 1, đăng ký trước theo
  từng quyển, hiệu chỉnh FDR trên toàn bộ đợt.
- Cỡ mẫu tối thiểu: như mục 1; mỗi quyển chỉ được kết luận khi luật của nó
  bắn ≥15 ca trên test.
- Tiêu chí đạt: như mục 1 cho từng luật; ghi rõ quyển + trang cho mọi luật.

## 5. Chuẩn hóa hạ tầng kiểm toán cho các đợt sau

- MANIFEST thống nhất path đầy đủ `runs/<alias>/<JOB>/<file>` (J0151 dùng
  path trần — xem KIEM_TOAN).
- Nhãn quyền/chức vụ riêng (để MP02 được kiểm đúng bài "quyền/thành tựu"
  thay vì proxy giàu lớn): cần nguồn công khai có chức vụ + năm bổ nhiệm,
  ≥100 ca AA/A có nhãn.
- Giữ nguyên quy trình: đăng ký trước (commit riêng) → khóa dự đoán (commit
  riêng) → chấm một lần → verify chạy lại. Đây là phần đợt 2 làm đúng và
  nên giữ nguyên cho mọi đợt sau.
