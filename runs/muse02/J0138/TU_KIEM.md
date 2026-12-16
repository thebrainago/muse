# J0138 — TU_KIEM (tự kiểm)

## Cách làm và kiểm chứng

- Đề bài lấy từ `jobs/J0138_muse02.md` trong muse-inbox sau khi pull bằng SSH; 21 bộ đầu vào và bảng J0137 được kiểm kê trực tiếp trong repo `thebrainago/muse` đã clone.
- Mọi tỷ lệ trong `BANG_G1.csv` được tính lại bằng `code/tinh_lai_g1.py` từ file chi tiết (`NHAN_DINH_TRUOC.csv`, `CHAM_DIEM.md`, `SU_KIEN.csv`, `DAI_VAN.csv`, `DIEM_TRUOC.csv` và các file tương đương), không chép từ SUMMARY của job gốc khi tính lại được. Chạy lại mã với `--repo` trỏ vào repo đầu vào tái lập đúng `BANG_G1.csv` đã nộp.
- Nền đa số tính theo từng câu rồi gộp có trọng số theo ô chấm được. Nền chéo chấm cửa sổ của người khác trên tiểu sử có mệnh đề chấm được. Hoán vị xáo hồ sơ dự đoán giữa người, giữ seed và số lần của job gốc khi job gốc đã ghi (J0132: 1000 lần seed 20261219; J0121: 10000 lần seed 20261216); p mới của J0138 ghi rõ cách tính trong CSV.
- Số trong `SUMMARY.md`, `THEO_MON.md`, `U2_DANH_GIA.md`, `DE_XUAT_TIEP.md` đối chiếu với `BANG_G1.csv` sau lần chạy mã cuối; `SUMMARY.md` dài 29 dòng.

## Chênh lệch phát hiện khi tính lại

- **J0117 gộp U**: p gốc 0,0549 (1000 lần), tính lại 20000 lần cho 0,0764. Cả hai ≥ 0,05 nên kết luận không đạt giữ nguyên; bảng J0137 ghi bộ này vượt nền là sai theo tiêu chí đăng ký của chính J0117.
- **J0132 U2**: p = 0,0390 tái lập đúng với 1000 lần hoán vị seed 20261219; tính lại 100000 lần cho p ≈ 0,0495. Kết quả đạt tiêu chí đăng ký nhưng sát ngưỡng; độ mong manh Monte Carlo được ghi trong CSV và `U2_DANH_GIA.md`.
- **J0121 F2**: `SU_KIEN.csv` có 9/24 người hôn nhân bền nên nền đa số tính lại là 62,5%; `TY_LE.md` ghi 8/24 và nền 66,7%. Cả hai số đều được ghi; kết luận không vượt nền có ý nghĩa không đổi.
- **J0123 câu cố định**: tính lại từ `SU_KIEN.csv` cho 29/48 = 60,4%; `TY_LE.md` báo 66,7%. File chi tiết ghi tuổi tan vỡ hôn nhân gồm cả góa, không phân biệt ly hôn pháp lý, nên con số ly hôn của TY_LE không tái lập được từ file đã nộp.
- **J0122 siêu thần**: `TY_LE.md` ghi p = 0,656, `TU_KIEM.md` của chính J0122 ghi 0,665, tính lại AUC cho 0,6738. Không số nào gần ngưỡng 0,05.
- **J0112/J0122 p sách bổ**: p tính lại theo AUC (0,1383 và 0,3512) khác p gốc theo chênh lệch trung bình (0,177 và 0,456); cả hai cách đều không đạt ý nghĩa.
- **J0119**: bảng J0137 ghi 120 ở cột số ca; đó là số nhận định mỗi nhánh, số người đúng là 24.

## Giới hạn tái lập

- Cửa sổ từng nhóm luận của J0132 không có trong file đã nộp; tỷ lệ/p theo nhóm lấy từ `TY_LE.md` của J0132 và ghi rõ không kiểm chứng độc lập được.
- Nền chéo/p của mệnh đề ánh xạ J0108 lấy từ `TY_LE_NEN.md` vì CSV ánh xạ không chứa bảng sự kiện chéo; tử số/mẫu số trúng được đếm lại từ CSV.
- Các bộ gốc không tính nền (J0084, J0085, J0086 dạng gốc) được ghi nền không có; nền của chúng chỉ qua chấm lại J0108/J0111.
- Phân loại J0124 vào Manh Phái/Tử Bình theo nhãn Tử Bình đảng thế của J0137; kết luận môn không đổi nếu tách riêng vì bộ này không vượt nền.
- J0138 là tổng hợp, không chọn mẫu mới và không chạy phép kiểm mới; ba đề xuất trong `DE_XUAT_TIEP.md` chưa được thực hiện và quyết định cỡ mẫu U2 (100 hay 120) vẫn chờ chủ việc.

## Kiểm tra gói nộp

- Chỉ nộp ghi chú/phân tích tự viết và mã tính lại; không PDF, không ảnh, không toàn văn sách, không khóa hay mật khẩu trong gói.
- Trích dẫn nguyên văn từ file nguồn giữ dưới 20 từ mỗi chỗ; phần lớn nội dung là diễn giải và số liệu tính lại kèm đường dẫn nguồn.
- `MANIFEST.json` được sinh từ file thật trong thư mục nộp; bytes và SHA-256 của từng đầu ra khớp file sau khi sinh, và cây thư mục trên remote được đối chiếu với MANIFEST sau khi push.
