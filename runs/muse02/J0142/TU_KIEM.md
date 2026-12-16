# J0142 — TU_KIEM (tự kiểm)

## Tái lập quy tắc J0111

- `code/tho70.py --reproduce-j0111` chạy trên dữ kiện sinh của 15 ca `runs/muse04/J0086/NHAN_VAT.csv` cộng 8 ca `runs/muse04/J0111/NHAN_VAT_MOI.csv`: dự đoán Q2 khớp **23/23** với cột Q2_tho70 của `runs/muse04/J0111/NHAN_DINH_TRUOC.csv`, và số ca đúng tái lập đúng **15/22** (ca Barack Obama không có kết cục, loại khỏi mẫu số như J0111). Không ca nào lệch dự đoán.
- Cung Lagna tính lại khớp cột lagna trong file gốc ở cả 23 ca. Độ Lagna lệch nhẹ ở bốn ca do quy ước giờ địa phương lịch sử: Jawaharlal Nehru 0,2° so 4,2° của file, Abraham Lincoln 0,9° so 3,8°, Muhammad Ali 14,5° so 26,5°, Nikola Tesla 15,8° so 19,2°. Cả bốn ca giữ nguyên cung Lagna nên nhà của Shani/Guru và dự đoán không đổi; lệch độ được ghi thẳng ở đây thay vì chỉnh quy ước giờ cho khớp độ. Quy ước giờ của mã (LMT trước năm giờ chuẩn, giờ chuẩn sau đó, BST Anh 1916–1945 kéo tới tháng 10) đã chốt trong đăng ký và là một phần của đóng băng.
- Một ca cho thấy quy ước giờ quyết định dự đoán: John Lennon với BST tháng 10/1940 cho Lagna Meena khớp file gốc; bỏ BST tháng 10 sẽ lật Lagna sang Mesha và đổi dự đoán. Đây là lý do đăng ký bắt buộc phân tầng độ nhạy Lagna ±30 phút ở đề chạy thật.

## Kiểm chứng khung ứng viên

- `KHUNG_MAU.csv` có 134 dòng ứng viên, 123 mức AA và 11 mức A; mọi dòng có ngày sinh dạng YYYY-MM-DD từ 1850 trở đi, giờ sinh dạng HH:MM, nơi sinh, mức tin cậy và URL Astro-Databank mở được theo mẫu trang cá nhân. Không cột nào chứa ngày mất, năm mất hay tuổi mất.
- Khớp loại trừ bằng tên chuẩn hóa trên 93 tên duy nhất của J0086/J0109/J0111/J0121/J0136 cho 0 trùng khớp đầy đủ; ca trùng họ duy nhất Eugene Gordon Lee so với Bruce Lee đã kiểm tay là hai người khác nhau.
- Kiểm chứng độc lập ngoài Astro-Databank: Patricia Highsmith, Rod Serling và George Hammack khớp ngày giờ nơi sinh với nguồn độc lập; Bernard Logue và Joan Sebastian xác nhận đã mất qua cáo phó/nguồn công khai. Kiểm chứng chỉ dùng tình trạng đã mất và dữ kiện sinh, không đưa thời điểm mất vào khung.
- Giới hạn ghi thẳng: dữ kiện sinh của 134 ứng viên lấy từ Astro-Databank tại 16/12/2026 và chỉ một mẫu nhỏ được kiểm chứng chéo độc lập ở J0142; đề chạy thật phải chốt bản chụp trang của từng người được chọn và xác minh lại giờ sinh ở khâu duyệt. Giờ tròn chiếm 63/134 ca; đăng ký gắn cờ giờ tròn và báo cáo phân tầng loại ca giờ tròn. Danh sách J0099 không có trong repo đầu vào nên chưa đối chiếu được ở J0142; đăng ký yêu cầu đối chiếu bổ sung trước khi chọn mẫu nếu chủ việc cung cấp danh sách.

## Phạm vi đã giữ

- J0142 không chọn mẫu chính thức, không sinh dự đoán cho ứng viên, không tra tuổi mất của ứng viên và không chấm ca nào. Việc tái lập J0111 dùng kết cục Q2 đã nộp của J0111 chỉ để kiểm chứng mã, đúng yêu cầu của đề.
- Không luận lá số chủ việc hay người đang sống; ứng viên trong khung đều là người đã mất theo danh mục năm mất của Astro-Databank và kiểm chứng độc lập ở các ca đã nêu.
- `SUMMARY.md` dài dưới 30 dòng; số 15/22, 23/23, 134 ứng viên, 123 AA/11 A và 0 trùng loại trừ khớp file chi tiết.

## Kiểm tra gói nộp

- Chỉ nộp ghi chú/phân tích tự viết, mã và bảng dữ kiện sinh công khai kèm URL; không PDF, không ảnh, không toàn văn sách, không khóa hay mật khẩu trong gói.
- Trích nguyên văn duy nhất là một dòng quy tắc Q2 của chính muse02 trong J0111, do đề yêu cầu chép nguyên văn; mọi trích dẫn khác giữ dưới 20 từ mỗi chỗ.
- `MANIFEST.json` sinh từ file thật; bytes và SHA-256 khớp sau khi sinh; cây remote đối chiếu với MANIFEST sau khi push.
