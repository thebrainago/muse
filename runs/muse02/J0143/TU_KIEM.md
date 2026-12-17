# J0143 — TU_KIEM (tự kiểm)

## Trình tự đóng băng và mức mù

- DANG_KY_TRUOC.md push riêng tại commit c13ea31833eb7ad7548bd04acb579635581ff8ca (sha256 d4e584b4763c3017dc72804642a8a30ca6419d80c583ac380b3323f4c72cbc82) trước khi chọn mẫu chi tiết; cỡ mẫu n = 120 chốt theo đề bài.
- Chọn mẫu chạy sau đăng ký: bốn khung duyệt A→Z theo họ trên bản chụp danh sách Wikipedia ngày 2026-12-17 (F1 xử lý 33 dòng, F2 33, F3 43 rồi sửa 9 ca lỗi truy cập 429 và duyệt lại tới dòng 35, F4 30). Khâu chọn mẫu chỉ xác minh ngày sinh, năm mất, giới, nơi sinh và sàn ba mốc nghề; đầu ra chọn mẫu không chứa biến cố đời.
- NHAN_DINH_TRUOC.csv push riêng tại commit 2bd6d253323d2510736b1412c34674760f3c1d08 (sha256 37edacbfbfaa0ae2de10f8a526967fc7e9fb1af57da9bd21a90957980f4c4ee7) trước khi thu sự kiện: 411 dòng (137 lá số × U2 chính/U4 đối chứng/U2 phụ thuật toán), không cột kết quả thật. Ba nhóm luận chỉ đọc bản tóm tắt ẩn danh (giới, trụ, nhật chủ, đại vận), không web, không tên/năm sinh; thuật toán chạy trên cùng lá số ẩn danh bằng bản đóng băng J0140 (sha256 khớp bản J0140; chạy lại đối chiếu J0132 tái lập 13/30 cùng vận, 7/30 trùng cửa sổ).
- Tám nhóm thu sự kiện chỉ nhận tên + ngày sinh + brief định nghĩa chặt; không nhóm nào mở file dự đoán; mỗi file facts mở đầu bằng dòng cam kết. Chấm và thống kê chạy sau khi đủ tám nhóm, bằng code/thong_ke.py.
- Mức mù là mức quy trình, không tuyệt đối: mẫu gồm nhân vật công khai (Botvinnik, Bronstein, Ayrton...), người luận có thể nhận diện lá số nổi tiếng từ cấu trúc trụ dù không có tên; khâu chọn mẫu biết tên nhưng không thu biến cố; điều phối viên biết cả hai phía nhưng không luận và không thu sự kiện. Giới hạn này ghi thẳng theo đăng ký mục 7.4.

## Kiểm tra số liệu

- Mọi cửa sổ kiểm bằng script: span ≤ 9; tuổi đầu U2 chính < 75; cửa sổ nằm trong đại vận chọn hoặc bắc hai vận kề. Cửa sổ trung vị tính lại từ ba file nhóm luận khớp NHAN_DINH_TRUOC.csv.
- Mọi tuổi sự kiện = năm − năm sinh kiểm bằng script ở khâu gộp facts; 120 mã đủ, không trùng; mọi biến cố có URL.
- Hoán vị: phân vị 95% chạy lại đúng seed khớp ở mọi phân tích; p 100000 lần cho tiêu chí chính 0,5739 so với p 1000 lần 0,5674 — cùng vùng kết luận.
- Số trong SUMMARY.md, TY_LE.md, CHAM_DIEM.md lấy từ cùng một lần chạy thong_ke.py và build_outputs.py; đối chiếu chéo: trúng chính 7 (NV14, NV44, NV48, NV56, NV62, NV71, NV108) khớp cả ba file.
- Phân loại lại J0117/J0132 theo danh mục chặt bằng code/phan_loai_lai.py với năm ghi đè thủ công có lý do ghi trong mã (NV12/NV18/NV22 của J0132 theo prong mất nguồn thu/quyết định chính thức; NV19 của J0117 xuống phụ); bảng kiểm tay từng biến cố đã rà soát trước khi chốt pooled_old.json.

## Giới hạn ghi thẳng

- 64/120 người không có biến cố chính định năm được; nền chéo 5,9% thấp hơn mô hình lực. Kết quả null ở chênh −0,0 điểm không phải do thiếu ca trúng tiềm năng ở một khung riêng: cả bốn khung đều 1–2 ca trúng.
- Một ca trúng (NV56) dựa trên biến cố một nguồn thứ cấp; loại nó kết luận không đổi (chi tiết KHOANG_TRONG.md mục 9).
- Phân loại NV97 (lưu đày cưỡng bức xếp tu_toi/chinh) là phán đoán biên của khâu sự kiện theo brief; biến cố nằm ngoài cửa sổ của ca đó.
- Ba cửa sổ thuật toán bắt đầu ≥ 75 do đoạn nửa sau của vận bắt đầu 70–74; giữ nguyên đầu ra đóng băng, cả ba ca trượt.
- Khâu sự kiện một số ca dựa trên đoạn trích tìm kiếm khi trang mở trực tiếp bị giới hạn tốc độ 429; mọi biến cố đều có URL từ kết quả công cụ và ít nhất hai nguồn cho mỗi người theo brief, nhưng độ sâu kiểm chứng không đồng đều giữa các ca.

## Kiểm tra gói nộp

- Chỉ nộp ghi chú/phân tích tự viết, mã và bảng sự kiện kèm URL; không PDF, không ảnh, không toàn văn sách, không khóa hay mật khẩu.
- Trích nguyên văn duy nhất là quy tắc U2/U4 của chính muse02 (J0117/J0140) do đăng ký yêu cầu chép nguyên văn; mọi trích dẫn khác dưới 20 từ mỗi chỗ.
- MANIFEST.json sinh từ file thật; bytes/SHA-256 khớp sau khi sinh; cây remote đối chiếu với MANIFEST sau khi push.
