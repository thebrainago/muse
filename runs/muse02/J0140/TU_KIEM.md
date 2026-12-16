# J0140 — TU_KIEM (tự kiểm)

## Phạm vi đã giữ

- J0140 chỉ soạn đăng ký và công cụ: không chọn mẫu, không lập lá số mẫu mới, không mở tiểu sử mẫu tương lai, không tính tỷ lệ trúng. Chạy thử thuật toán chỉ đọc dữ kiện sinh trong `runs/muse02/J0132/NHAN_VAT.csv` và cửa sổ trung vị đã nộp trong `runs/muse02/J0132/NHAN_DINH_TRUOC.csv`; không mở SU_KIEN.csv của J0132.
- Cỡ mẫu không được chọn: mọi vị trí [n] trong đăng ký trình bày hai phương án 100 và 120 kèm lực thống kê từng phương án.
- Không luận lá số chủ việc hay người đang sống; lá số chạy thử là của 30 người đã mất trong J0132 và chỉ dùng dữ kiện sinh.

## Kiểm chứng thuật toán

- `code/u2_algo.py --test-j0132` tái lập đúng số đã báo: trùng đại vận 13/30, trùng đúng cửa sổ 7/30, lệch tuyệt đối trung bình tuổi đầu 15,2 năm và tuổi cuối 13,7 năm, trung vị lệch 10/10 năm. Hai lần chạy liên tiếp cho đầu ra giống hệt nhau (xác định).
- Hai ví dụ kiểm tra tay trong đặc tả: NV09 chọn Tân Dậu [34, 43] trùng trung vị; NV01 chọn Canh Tuất [34, 38] khác trung vị Đinh Mùi [64, 68]. Lệch của NV01 giữ nguyên, không sửa trọng số để khớp.
- Phiếu G dự phòng không kích hoạt ở ca nào trong 30 ca; đoạn cửa sổ cho 21 ca nửa sau vận, 9 ca trọn vận, 0 ca nửa đầu vận.
- Ba điểm diễn giải đã chốt trong `THUAT_TOAN_U2.md` và là một phần của đóng băng: phân biệt A4/R3 theo căn thể hay căn đảng; R4/R6 không tính quan sát bị chế; A6 chỉ tính khắc đảng dụng chính hoặc khắc ấn trong quan hệ quan ấn. Hai nhãn giai đoạn trường sinh trong ví dụ tính tay của bản thảo trước (Ất mộ Mùi, Đinh mộ Tuất) không khớp bảng chuẩn (cả hai là dưỡng); mã theo bảng chuẩn và lựa chọn vận của hai ví dụ không đổi.
- Giới hạn ghi thẳng: thuật toán trùng đại vận với trung vị ba nhóm chỉ 43,3% trên J0132. Đây là đo độ đồng thuận giữa hai quy trình dự đoán, không phải đo độ đúng; J0140 không chấm kết cục nên không kết luận thuật toán tốt hay xấu về biến cố.

## Kiểm chứng khung mẫu và đăng ký

- Số đếm khung trong `KHUNG_MAU.csv` khớp bảng trong `KHUNG_MAU.md` và mục 3.2 của đăng ký: 582/362/841/260 người đủ điều kiện cho bốn khung chính, 214 và 191 cho hai khung dự phòng; trùng loại trừ chắc 3/3/0/9/1/0.
- Danh sách loại trừ tên đầy đủ của J0084, J0107, J0117, J0123, J0132 trong `KHUNG_MAU.md` trích trực tiếp từ NHAN_VAT.csv của từng đề (15/24/27/24/30 tên).
- Quy tắc U2 trong đăng ký chép đúng văn bản của `runs/muse02/J0132/DANG_KY_TRUOC.md` mục 2; định nghĩa biến cố chặt sửa đúng bốn điểm J0132 KHOANG_TRONG.md đã chỉ ra.
- Số liệu U2 trong đăng ký (J0117 9/27 p = 0,0030; J0132 11/30 p = 0,0390; gộp 20/57 p = 0,0010; loại biên giới 14/57 p = 0,0060; lực 0,90/0,92) khớp `runs/muse02/J0138/U2_DANH_GIA.md` và `runs/muse02/J0132/TY_LE.md`.
- `SUMMARY.md` dài dưới 30 dòng và mọi số trong SUMMARY khớp file chi tiết.

## Kiểm tra gói nộp

- Chỉ nộp ghi chú/phân tích tự viết và mã; không PDF, không ảnh, không toàn văn sách, không khóa hay mật khẩu trong gói.
- Trích nguyên văn duy nhất dài là quy tắc U2 của chính muse02, do đề yêu cầu chép đúng để đăng ký tự chứa; mọi trích dẫn nguồn khác giữ dưới 20 từ mỗi chỗ.
- `MANIFEST.json` sinh từ file thật; bytes và SHA-256 khớp sau khi sinh; cây remote đối chiếu với MANIFEST sau khi push.
