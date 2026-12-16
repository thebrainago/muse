# ĐĂNG KÝ TRƯỚC — Lặp lại mệnh đề thọ trên 70 của Vedic (J0111 Q2)

**Trạng thái văn bản:** bản đăng ký hoàn chỉnh do J0142 soạn, sẵn sàng dùng cho đề lặp lại mệnh đề thọ trên 70 khi chủ việc giao đề đó. J0142 không chạy mẫu: chưa chọn mẫu chính thức, chưa tra tuổi mất của ứng viên, chưa chấm ca nào. Khi giao đề chạy thật, điền mã đề và ngày đăng ký, push file này thành DANG_KY_TRUOC.md của đề đó trước khi chọn mẫu chi tiết, rồi mới sinh dự đoán và đóng băng trước khi tra tuổi mất.

- Đề chạy thật: [mã đề khi giao], muse02. Môn: Vedic (Jyotisha). Cổng: G1.
- Cam kết: quy tắc dự đoán, mẫu, định nghĩa kết cục, cách chấm, nền và tiêu chí dưới đây chốt tại thời điểm đăng ký. Không đổi quy tắc hay ngưỡng sau khi xem kết quả. Phân tích ngoài đăng ký, nếu có, ghi rõ là hậu nghiệm.

## 1. Câu hỏi nghiên cứu

Trong J0111, năm câu hỏi nhị phân cơ học trên 23 người cho kết quả gộp 53/114 = 46,5% so nền đa số khoảng 57,9% (p hoán vị 0,695) — không vượt nền (`runs/muse04/J0111/CHAM_LAI.md`, `TY_LE_NEN.md`). Chỉ Q2 "sống thọ tới ít nhất 70 tuổi" vượt nền của chính nó ở mức danh nghĩa: 15/22 = 68,2% so nền đa số 54,5%. Q2 được chọn sau khi thấy kết quả của năm câu, nên con số 68,2% là giá trị lớn nhất trong năm câu và kỳ vọng phải tính co lại. Đề chạy thật kiểm chứng duy nhất mệnh đề thọ trên 70 như tiêu chí chính, trên mẫu mới độc lập, với quy tắc J0111 giữ nguyên văn. Bốn câu còn lại của J0111 không chạy lại, để tránh chọn hậu nghiệm lần nữa. Kết quả quyết định: đạt thì Vedic có mệnh đề nhị phân đầu tiên qua chuẩn G1; không đạt thì đóng hướng câu nhị phân cơ học theo bhava, và mọi phép kiểm Vedic sau đó phải bắt đầu từ một quy tắc ứng kỳ đóng băng mới.

## 2. Quy tắc dự đoán đóng băng (nguyên văn J0111)

Quy tắc cơ học của J0111, chép đúng từ `runs/muse04/J0111/CA_MOI.md`:

> Q2 thọ trên 70 khi Shani ở 1/4/5/7/9/10 hoặc Guru ở 1/5/9

Cách tính lá số giữ đúng J0111 (`runs/muse04/J0111/CHAM_LAI.md` mục 1.2): dự đoán sinh cơ học từ lá số sidereal Lahiri, whole-sign bhava tính từ Lagna, bằng quy tắc đóng băng trong mã tính, không sửa tay theo từng người. Cài đặt chuẩn là `code/tho70.py` của J0142: pyswisseph với ayanamsa Lahiri, Lagna từ Ascendant sidereal, nhà của hành tinh = (cung hành tinh − cung Lagna) mod 12 + 1. Dự đoán 1 (thọ trên 70) khi nhà của Shani thuộc {1, 4, 5, 7, 9, 10} hoặc nhà của Guru thuộc {1, 5, 9}; ngược lại dự đoán 0.

Quy ước giờ địa phương → UTC của mã, chốt tại đây: giờ trung bình địa phương (LMT = kinh độ × 4 phút) trước năm nơi sinh áp dụng giờ chuẩn; giờ chuẩn sau đó; giờ mùa hè Anh (BST +1) từ 1916 trong tháng 4–9, riêng 1939–1945 kéo tới tháng 10. Bảng tọa độ và năm giờ chuẩn theo nơi sinh nằm trong `code/tho70.py` và là một phần của đóng băng; nơi sinh ngoài bảng phải bổ sung tọa độ kèm nguồn vào bảng trước khi sinh dự đoán của ca đó, ghi trong NOTES của đề chạy thật.

Tái lập: `code/tho70.py` chạy lại trên dữ kiện sinh của 23 người J0111 cho dự đoán khớp 23/23 với `runs/muse04/J0111/NHAN_DINH_TRUOC.csv` và tái lập đúng 15/22 ca đúng của Q2 (một ca Barack Obama không có kết cục vì còn sống, loại khỏi mẫu số như J0111 đã làm).

## 3. Mẫu

### 3.1. Tiêu chuẩn chung

- Đã mất trước 2026-01-01; sinh từ 1850 trở đi; ngày sinh, giờ sinh và nơi sinh đầy đủ kèm URL nguồn.
- Mức tin cậy giờ sinh AA hoặc A theo Rodden Rating của Astro-Databank (AA: giấy khai sinh/hồ sơ sinh; A: giờ do chính người đó hoặc người thân trích dẫn). Mức B, C, DD, X không vào mẫu chính.
- Cỡ mẫu: **100 người**. Cơ sở: hiệu ứng co lại kỳ vọng khoảng 62–65% so nền khoảng 55% cho lực khoảng 0,70–0,83 ở n = 100; n = 60 không đủ. Nếu khung ứng viên không đủ 100 người qua lọc, báo số thật và ghi rõ lực kỳ vọng tương ứng trong SUMMARY, không hạ chuẩn mức tin cậy giờ để bù số.
- Không thuộc danh sách loại trừ ở 3.3.

### 3.2. Khung ứng viên và quy tắc chọn

Khung ứng viên do J0142 lập ở `KHUNG_MAU.csv`/`KHUNG_MAU.md`: danh sách người đã mất có dữ kiện sinh mức AA/A từ Astro-Databank, gồm tên, ngày sinh, giờ sinh, nơi sinh, mức tin cậy và URL; khung không ghi ngày mất hay tuổi mất. Đề chạy thật chọn mẫu từ khung theo thứ tự họ A→Z của tên hiển thị, duyệt lần lượt, lấy người thỏa 3.1 và 3.3, bỏ qua và ghi lý do người không thỏa (thiếu giờ sinh đầy đủ, mức tin cậy dưới A, thuộc loại trừ, ngày sinh tranh cãi không phân xử được). Dừng khi đủ 100 người. Nếu khung cạn trước khi đủ, bổ sung ứng viên từ cùng nguồn Astro-Databank theo cùng tiêu chuẩn và cùng thứ tự duyệt, ghi rõ phần bổ sung trong NOTES. Khâu chọn mẫu chỉ xác minh dữ kiện sinh và tình trạng đã mất, không tra tuổi mất và không ghi năm mất vào hồ sơ chọn mẫu.

### 3.3. Danh sách loại trừ (không dùng lại)

Loại trừ mọi người đã dùng ở J0086 (15), J0109 (24), J0111 (23), J0121 (24) và J0136 (30), danh sách tên đầy đủ trích từ NHAN_VAT.csv/NHAN_DINH_TRUOC.csv của từng đề và ghi ở `KHUNG_MAU.md` của J0142. Danh sách J0099 nêu trong đề J0142 không có trong repo đầu vào tại commit J0142 dùng; J0111 ghi rõ tám ca mới của nó không trùng danh sách J0099, và đề chạy thật phải đối chiếu thêm danh sách J0099 nếu chủ việc cung cấp trước khi chọn mẫu, ghi kết quả đối chiếu trong NOTES.

### 3.4. Dữ kiện sinh tranh cãi

Ngày/giờ sinh tranh cãi giữa các nguồn: ghi MAU_THUAN cả hai phía kèm URL, chọn phía có mức tin cậy Rodden cao hơn hoặc nhiều nguồn độc lập xác nhận hơn làm chính; ca mà hai phía cho dự đoán khác nhau đưa vào phân tầng độ nhạy ở mục 5, không chọn phía theo kết cục. Giờ sinh tròn (đúng giờ chẵn) vẫn tính nếu mức AA/A, nhưng gắn cờ giờ tròn để báo cáo phụ.

## 4. Quy trình mù và đóng băng dự đoán

1. Khâu chọn mẫu xác minh dữ kiện sinh và tình trạng đã mất; hồ sơ chọn mẫu không chứa ngày mất, năm mất hay tuổi mất.
2. Dự đoán sinh bằng `code/tho70.py` từ bảng dữ kiện sinh đã ẩn danh (mã ca, ngày sinh, giờ sinh, nơi sinh), không tên. Người chạy script không tra tiểu sử.
3. NHAN_DINH_TRUOC.csv gồm ma_ca, ngay_sinh, gio_sinh, noi_sinh, lagna, nha_shani, nha_guru, du_doan_tho70; không cột kết quả thật. Commit và push riêng trước khi tra tuổi mất; ghi mã commit và sha256 vào NOTES.md.
4. Chỉ sau bước 3, khâu kết cục mới tra tuổi mất từ nguồn công khai độc lập với Astro-Databank khi có thể (Wikipedia, Britannica, trang cơ quan), ghi năm mất và URL vào SU_KIEN.csv. Khâu kết cục không mở NHAN_DINH_TRUOC.csv và không chấm trúng/trượt.
5. Mức mù ghi thẳng trong TU_KIEM.md của đề chạy thật: mẫu là người công khai nên mù là mù quy trình, không phải mù tuyệt đối; người chạy script chỉ nhận dữ kiện sinh ẩn danh, người tra tuổi mất không thấy dự đoán.

## 5. Kết cục, nền, tiêu chí và phân tầng phụ

- Kết cục: thọ trên 70 = tuổi mất từ 70 trở lên, tuổi = năm mất − năm sinh, hiệu chỉnh theo tháng/ngày khi nguồn cho ngày mất đầy đủ (chưa tới sinh nhật thứ 70 thì tính 0). Người mất năm 2026 trở đi không vào mẫu theo 3.1.
- Nền: nền đa số của mẫu (tỷ lệ đáp án đông nhất giữa thọ trên 70 và không). Báo cáo kèm tỷ lệ thật thọ trên 70 của mẫu.
- Hoán vị: xáo trộn dự đoán giữa người 10000 lần, seed 20261220; p = (số lần hoán vị ≥ quan sát + 1)/10001; báo trung bình và phân vị 95%.
- **Tiêu chí chính duy nhất:** tỷ lệ trúng cao hơn nền đa số VÀ p hoán vị < 0,05. Đạt thì mệnh đề thọ trên 70 qua chuẩn G1 ở dạng mệnh đề nhị phân; không đạt thì đóng hướng này theo mục 1. Không vùng xám, không cứu bằng phân tầng phụ.
- Phân tầng phụ đăng ký trước, chỉ báo cáo: (a) độ nhạy Lagna ±30 phút — chạy lại dự đoán với giờ sinh dịch −30 và +30 phút, báo số ca đổi dự đoán và tỷ lệ trúng ở hai đầu khoảng; ca đổi dự đoán gắn cờ nhạy giờ, không loại khỏi tiêu chí chính; (b) tách theo mức tin cậy AA và A; (c) tách theo giới và theo khoảng năm sinh (1850–1899 / 1900–1949 / 1950+); (d) loại ca giờ tròn. Mọi phân tầng báo tỷ lệ trúng và nền của tầng, không đổi tiêu chí chính.

## 6. Trình tự đóng băng

1. DANG_KY_TRUOC.md (file này, sau khi điền mã đề và ngày) commit và push trước khi chọn mẫu chi tiết; ghi mã commit và sha256 vào NOTES.md. Khung ứng viên của J0142 đã lập trước bước này và chỉ chứa dữ kiện sinh.
2. Chọn mẫu, sinh dự đoán bằng script, NHAN_DINH_TRUOC.csv commit và push riêng trước khi tra tuổi mất.
3. Chỉ sau bước 2 mới tra tuổi mất và chấm.

## 7. Đầu ra của đề chạy thật

DANG_KY_TRUOC.md, NHAN_DINH_TRUOC.csv, NHAN_VAT.csv, SU_KIEN.csv (năm mất + URL), CHAM_DIEM.md, TY_LE.md, BANG_BIEN_THE.md, THUC_CHIEN.md, KHOANG_TRONG.md, TU_KIEM.md, INDEX.md, THONG_TIN_NGUON.md, SUMMARY.md, NOTES.md (commit đăng ký, commit nhận định, sha256), MANIFEST.json (job_type "lap-lai-tho70-vedic"), code/ (tho70.py và mã thống kê).

## 8. Quy tắc chất lượng

- Tiếng Việt có dấu; giữ thuật ngữ gốc Vedic trong ngoặc khi cần; phân biệt phần nguồn nói và phần suy luận.
- Mọi ca, ngày giờ sinh, tuổi mất kèm URL nguồn công khai copy nguyên văn từ kết quả công cụ. Không bịa ca, ngày giờ sinh hay URL. Chỗ chưa chắc ghi "chưa chắc"; mâu thuẫn ghi MAU_THUAN cả hai phía, chưa kết luận.
- Chỉ nguồn hợp pháp: Astro-Databank, Wikipedia, Britannica, trang cơ quan/hội nghề công khai, archive.org public domain. Không LibGen, Anna's Archive; không đăng nhập Scribd.
- Làm đủ và kỹ, không làm qua loa: mỗi file phân tích có nội dung thật, SUMMARY khớp số liệu file chi tiết.
- Chỉ nhân vật công khai đã mất theo đề; không luận lá số người đang sống được chỉ định riêng.
- Kết luận ghi thẳng đạt hay không đạt theo tiêu chí mục 5, không cứu kết quả bằng phân tích hậu nghiệm.
