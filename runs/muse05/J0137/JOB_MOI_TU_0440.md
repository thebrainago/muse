# JOB_MOI_TU_0440 — Ba job mới từ lượt 04:40 ngày 16/12/2026 (J0132, J0133, J0136)

Phạm vi đọc: đề J0132, J0133, J0136 trong muse-inbox và toàn bộ thư mục kết quả tương ứng trong repo muse đã clone. Các số dưới đây chỉ lấy từ file của từng job; chỗ file không ghi thì ghi “không có”. Đây là kiểm kê/tổng hợp, không chấm lại ca và không sửa kết luận của job gốc.

## 1. J0132 — muse02 — Manh Phái, lặp lại tiền cứu U2

### Đề và mục tiêu

Đề yêu cầu lặp lại trên mẫu mới, độc lập, ít nhất 30 người ít nổi tiếng đã mất, tín hiệu U2 của J0117: chọn trước một cửa sổ đại vận tối đa 10 năm, trước tuổi 75, rồi kiểm xem trong cửa sổ có biến cố lớn bất lợi thuộc danh mục đã đăng ký hay không. Quy tắc U2 phải đóng băng nguyên văn từ J0117, U2 là tiêu chí chính duy nhất; U1 và U4 chỉ tham khảo. Mục tiêu là kiểm tra một phát hiện hậu nghiệm của J0117 bằng một lần tiền cứu độc lập, không phải kiểm chứng toàn bộ Manh Phái.

### Mẫu và nguồn

- Mẫu cuối: 30 người đã mất, ít nổi tiếng theo cách chọn của job, gồm 10 kiến trúc sư, 3 nhạc trưởng và 17 vận động viên Olympic nữ môn điền kinh; nữ 17/30, sinh sau 1920 là 14/30, cả 30 ca đều chỉ có ba trụ vì không có giờ sinh đủ tin cậy (`runs/muse02/J0132/SUMMARY.md`, `runs/muse02/J0132/NOTES.md`).
- Ba khung danh sách công khai là danh sách kiến trúc sư, nhạc trưởng và vận động viên Olympic nữ điền kinh trên Wikipedia; duyệt theo họ, ghi người bị bỏ qua và lý do trong hồ sơ làm việc, tóm tắt ở `runs/muse02/J0132/THONG_TIN_NGUON.md` và `runs/muse02/J0132/NOTES.md`.
- Khung nhạc trưởng cạn vì trang danh sách chuyển sang nhạc trưởng đương nhiệm: chỉ 3/10 người dự kiến đủ điều kiện, nên job bù 7 người từ danh sách vận động viên theo điều khoản dự phòng đã đăng ký. Hệ quả là mẫu cuối lệch mạnh về vận động viên nữ so với thiết kế ba nghề cân bằng hơn.
- Ngày sinh, năm mất và URL từng người nằm ở `runs/muse02/J0132/NHAN_VAT.csv` (30 dòng dữ liệu); biến cố thật, tuổi và URL nằm ở `runs/muse02/J0132/SU_KIEN.csv`. Job ghi 75 biến cố trên 30 người, trong đó 20 biến cố được gắn cờ biên giới; 3/30 người không có biến cố định năm được (`runs/muse02/J0132/TY_LE.md`, `runs/muse02/J0132/NOTES.md`).
- Job khẳng định mẫu không trùng J0117 và các bộ loại trừ của đề; chi tiết đối chiếu hai mẫu ở `runs/muse02/J0132/SO_SANH_J0117.md`.

### Phương pháp

- Đăng ký trước: `runs/muse02/J0132/DANG_KY_TRUOC.md` được ghi là đã push trước khi chọn mẫu chi tiết, commit `4df3713a3f8da6048114d39c26d395f3c056ee60`. Nhận định đóng băng ở `runs/muse02/J0132/NHAN_DINH_TRUOC.csv` gồm 111 dòng: 30 người × U2/U1/U4 cộng 7 lá số biến thể × 3 mệnh đề; commit riêng `9222c7626b14112d1f693700c0b18a7ed098834a`, trước khi mở tiểu sử để thu biến cố (`runs/muse02/J0132/NOTES.md`, `runs/muse02/J0132/TU_KIEM.md`).
- Mù: ba nhóm luận độc lập chỉ nhận lá số ẩn danh gồm giới, ba trụ và dãy đại vận theo tuổi; không nhận tên, năm sinh hay tiểu sử. Cửa sổ chính thức là trung vị của ba nhóm, chốt trước trong đăng ký. Khâu chọn mẫu và khâu thu sự kiện tách vai với khâu luận/chấm. Job tự ghi mức mù đạt ở mức quy trình, không tuyệt đối, vì khả năng nhận diện từ lá số của người ít nổi tiếng thấp nhưng không bằng không (`runs/muse02/J0132/TU_KIEM.md`).
- Tỷ lệ nền: nền chéo, tức cửa sổ của người này chấm trên tiểu sử của người khác, mọi cặp khác nhau; 870 cặp. Hoán vị cửa sổ ↔ tiểu sử 1.000 lần, seed 20261219; p tính theo số lần hoán vị đạt ít nhất mức quan sát, cộng một ở tử và mẫu. Tiêu chí chốt trước: U2 cao hơn nền chéo và p < 0,05 (`runs/muse02/J0132/TY_LE.md`).
- Độ nhạy đăng ký trước gồm loại biến cố biên giới, dịch cửa sổ ±2 năm, từng nhóm luận riêng, lá số biến thể do tranh cãi ngày sinh, mốc đỉnh nghề thay thế cho U4 và phân tích gộp phụ với J0117.
- Đây là tiền cứu theo nghĩa quy tắc, mẫu, nhận định và tiêu chí được đóng băng trước khi đối chiếu kết cục của mẫu mới; biến cố vẫn là biến cố lịch sử đã xảy ra, nên không phải dự báo tương lai theo thời gian thực.

### Kết quả chính

- Phân tích chính U2: trúng 11/30 = 36,7%; nền chéo 22,8%; trung bình hoán vị 23,0%; phân vị 95% của hoán vị 33,3%; p = 0,0390. Theo tiêu chí chốt trước, job kết luận U2 vượt nền trên mẫu mới (`runs/muse02/J0132/SUMMARY.md`, `runs/muse02/J0132/TY_LE.md`, `runs/muse02/J0132/CHAM_DIEM.md`).
- Độ bền trên riêng J0132 yếu: loại biến cố biên giới còn 7/30 = 23,3%, nền chéo 17,2%, p = 0,2268, không đạt. Bốn trong 11 ca trúng chỉ trúng nhờ biến cố biên giới. Từng nhóm luận riêng đạt 33,3%, 26,7% và 30,0%, p khoảng 0,15–0,19, không nhóm nào đạt; chỉ cửa sổ trung vị ba nhóm đạt. Dịch cửa sổ +2 năm cho 10/30 = 33,3%, p = 0,1409; dịch −2 năm giữ 11/30, p = 0,0440 (`runs/muse02/J0132/TY_LE.md`).
- U1 tham khảo: 6/30 = 20,0%, nền chéo 12,9%, p = 0,1568, không vượt nền theo hoán vị. U4 tham khảo: 3/30 = 10,0%, nền chéo 19,7%, p = 0,9640, dưới nền (`runs/muse02/J0132/TY_LE.md`).
- Phân tích phụ gộp J0117 và J0132: 57 người, U2 trúng 20/57 = 35,1%, nền chéo 17,0%, p = 0,0010; loại biến cố biên giới còn 14/57 = 24,6%, nền chéo 13,6%, p = 0,0060 (`runs/muse02/J0132/SO_SANH_J0117.md`). Đây là bằng chứng nhất quán hai mẫu, nhưng là phân tích phụ gộp mẫu cũ với mẫu mới, không thay thế độ bền còn yếu của riêng J0132.
- Đối chiếu J0117: J0117 có U2 9/27 = 33,3%, nền chéo 10,5%, p = 0,0030; loại biên giới 7/27 = 25,9%, p = 0,0070. Tỷ lệ trúng thô của hai mẫu gần nhau, nhưng nền chéo J0132 cao hơn gấp đôi vì mật độ biến cố định năm được dày hơn, nên khoảng cách trên nền hẹp hơn (`runs/muse02/J0132/SO_SANH_J0117.md`).

### Độ bền và giới hạn

- Cỡ mẫu 30 người vẫn nhỏ: chênh lệch chính là 11 ca trúng so với kỳ vọng nền khoảng 7 ca theo cách diễn giải của job; p = 0,0390 nằm gần ngưỡng 0,05 và mất ý nghĩa ở nhiều phân tích độ nhạy hợp lý. Job tự đề xuất kiểm chứng khẳng định với mẫu ít nhất 60 người, trong phần khoảng trống nêu 60–100 người (`runs/muse02/J0132/KHOANG_TRONG.md`).
- Kết quả phụ thuộc định nghĩa biến cố biên giới, đặc biệt mất cha/mẹ tuổi già, bệnh/chấn thương không rõ mức nặng và rời vị trí không có quyết định chính thức. Mẫu lệch về vận động viên nữ làm chấn thương thể thao trở thành loại biên giới gây tranh cãi nổi bật.
- Kết quả cũng phụ thuộc cửa sổ đồng thuận trung vị ba nhóm. Trung vị đã chốt trước nên không phải chọn hậu nghiệm, nhưng một quy trình luận duy nhất, đóng băng chi tiết thành thuật toán, chưa được kiểm chứng.
- Cả 30 ca thiếu giờ sinh, nên đóng góp của trụ giờ chưa đo được. Có tranh cãi ngày sinh ở một số ca và 7 lá số biến thể; một ca phát hiện tranh cãi năm sinh sau khi dự đoán đã đóng băng, job ghi không đổi U2 của ca đó nhưng U1 tham khảo chưa chắc (`runs/muse02/J0132/NOTES.md`, `runs/muse02/J0132/TU_KIEM.md`).
- Tử vong do bệnh nặng/tai nạn của chính người đó được tính là biến cố ở tuổi mất theo đăng ký; job tự ghi quy ước này gộp một phần tín hiệu tuổi mất vào U2 và nên tách ở kiểm chứng sau.
- Hồ sơ biến cố của người ít nổi tiếng không đều; biến cố bị bỏ sót có thể tạo trượt giả. Ngược lại, biến cố mềm/biên giới có thể tạo trúng giả. Cả hai chiều đều được job ghi nhận, nhưng không có ước lượng định lượng riêng cho sai số thu thập biến cố: không có.

### Kết luận của chính job

Job kết luận thẳng: U2 lặp lại được trên mẫu mới và vượt nền theo tiêu chí đăng ký, đồng thời cảnh báo bằng chứng còn mỏng, phụ thuộc biến cố biên giới và cửa sổ đồng thuận. Job không kết luận Manh Phái nói chung đúng; U1, U4 và các thành phần khác được nêu là vẫn không vượt nền, nên cổng toàn hệ thống chưa đạt. U2 được job coi là ứng viên duy nhất đáng đưa vào kiểm chứng khẳng định mẫu lớn hơn với định nghĩa biến cố chặt hơn (`runs/muse02/J0132/SUMMARY.md`, `runs/muse02/J0132/KHOANG_TRONG.md`).

### Cờ chất lượng

- `runs/muse02/J0132/MANIFEST.json`: status `done`; started_at `2026-12-16T04:41:24+07:00`, finished_at `2026-12-16T05:43:56+07:00`, thời lượng ghi trong MANIFEST là 62 phút 32 giây.
- Số file: 19 file kể cả MANIFEST.json; 18 output được liệt kê trong MANIFEST. Tổng dung lượng thực tế của thư mục: 238.543 bytes.
- File chỉ vài trăm byte: không có. File nhỏ nhất là `runs/muse02/J0132/INDEX.md` 1.863 bytes; các file dữ liệu chính lớn hơn rõ rệt, ví dụ `CA.md` 56.682 bytes, `SU_KIEN.csv` 65.138 bytes, `NHAN_DINH_TRUOC.csv` 29.388 bytes.
- `runs/muse02/J0132/SUMMARY.md`: 2.638 bytes. Đủ mỏng gọn nhưng không mỏng nội dung: có mẫu, phương pháp, kết quả chính, độ bền, phân tích gộp, kết luận và commit đóng băng; số liệu khớp `TY_LE.md` và `SO_SANH_J0117.md` ở các chỉ tiêu đã kiểm.
- Cờ chính không nằm ở độ dài file mà ở độ bền thống kê: p chính gần ngưỡng, độ nhạy loại biên giới và từng nhóm luận không đạt, mẫu lệch nghề/giới do khung danh sách cạn, toàn bộ thiếu giờ sinh.

## 2. J0133 — muse01 — Kỳ Môn, làm lại J0116 về cung mệnh trong bài giảng

### Đề và mục tiêu

Đề yêu cầu làm lại J0116 bằng nguồn phụ đề thay thế hợp pháp để phân loại phép định cung mệnh/niên mệnh/bản mệnh trong bài giảng Kỳ Môn: theo can năm, can ngày, can giờ hay cách khác. Mục tiêu ít nhất 10 bài giảng/video có nội dung cung mệnh; mỗi nguồn phải ghi kênh/tác giả, URL, loại phụ đề, mốc thời gian đoạn nói về cung mệnh, câu then chốt ngắn, diễn giải, phân loại phép, và có nói năm Giáp, thiên bàn/địa bàn, ký trung cung hay không. Nếu không lấy được phụ đề, phải ghi từng lần thử gồm lệnh/cách, lỗi và thời gian, rồi mới bù bằng bài giảng/bài viết web công khai và ghi rõ là nguồn hiện đại. Đây không phải phép thử ca thật, nên không có tỷ lệ nền hay hoán vị theo thiết kế.

### Mẫu và nguồn

- Job báo cáo 10 nguồn W01–W10, nhưng không phải 10 phụ đề bài giảng: phụ đề YouTube vẫn 0/8; Bilibili chỉ có metadata, không trích được phụ đề CC. Phần bù là bài giảng web, ghi chép lớp, mô tả khóa, một nguồn sách nội bộ của job trước và một bài đăng/mô tả khóa trên Facebook (`runs/muse01/J0133/PHU_DE_GHI_CHU.md`, `runs/muse01/J0133/VIDEO.csv`, `runs/muse01/J0133/NGUON_THU.csv`).
- Phân loại 10 nguồn: can năm 2; can ngày 5; hỏi việc/không luận mệnh đời 2; chưa rõ 1 (`runs/muse01/J0133/BANG_BANG_CHUNG.md`, `runs/muse01/J0133/SUMMARY.md`).
- Trong nhóm can ngày, job ghi một nguồn là can ngày kèm chi năm; các nguồn còn lại thuộc dòng mệnh bàn hiện đại, trong đó có hệ Destiny Palace/Life Stem gắn với Joey Yap và nguồn thừa nhận đây là tầng mới do Joey Yap tạo. Nhóm can năm gồm hai nguồn niên mệnh/đoạn sự mà job cho là khớp hướng cổ thư hơn (`runs/muse01/J0133/PHU_DE_GHI_CHU.md`, `runs/muse01/J0133/DOI_CHIEU.md`).
- URL từng nguồn nằm ở `runs/muse01/J0133/VIDEO.csv`; lần thử nguồn nằm ở `runs/muse01/J0133/NGUON_THU.csv` với 4 dòng dữ liệu. Mốc thời gian đoạn nói về cung mệnh: không có. Câu then chốt nguyên văn ngắn cho từng nguồn: không có. Thông tin năm Giáp/ký trung cung theo từng nguồn: không có, ngoài ghi chú chung rằng chỉ W04 nói rõ thiên bàn, còn lại không nói (`runs/muse01/J0133/PHU_DE_GHI_CHU.md`).

### Phương pháp

- Đăng ký trước: không có, và đề không yêu cầu đăng ký trước cho job phân loại nguồn này.
- Mù: không có; không áp dụng cho phân loại bài giảng, nhưng job cũng không ghi quy trình mã hóa độc lập hay kiểm tra liên người chấm: không có.
- Tỷ lệ nền: không có; hoán vị: không có. Đây không phải ca thật nên hai mục này không phải thiếu sót theo thiết kế, nhưng cũng không được dùng số đếm 5/10 để suy ra xác suất đúng của phép can ngày.
- Cách thử phụ đề được ghi rất tóm tắt: YouTube 0/8 do timeout qua proxy; thử client Android còn chờ phê duyệt/timeout; Bilibili chỉ metadata; sau đó tìm web bằng ba ngôn ngữ và phân loại 10 nguồn. Lệnh đầy đủ, mã lỗi chi tiết và thời gian từng lần thử: không có trong `NGUON_THU.csv`, dù đề yêu cầu ghi các mục này nếu thất bại.
- Phân loại dựa trên ghi chú một dòng cho mỗi nguồn trong `PHU_DE_GHI_CHU.md`, không có transcript, không có mốc phút, không có trích đoạn kiểm chứng được trong thư mục kết quả.

### Kết quả chính

- Kết quả đếm nguồn: can năm 2/10, can ngày 5/10, hỏi việc/không mệnh 2/10, chưa rõ 1/10 (`runs/muse01/J0133/BANG_BANG_CHUNG.md`).
- So với J0116 theo số job tự ghi: J0116 có can năm 1, can ngày 2, hỏi việc 1; J0133 mở rộng số nguồn và thấy can ngày chiếm đa số trong nhóm bài giảng mệnh bàn hiện đại được thu thập (`runs/muse01/J0133/BANG_BANG_CHUNG.md`).
- Đối chiếu của job: cổ thư ở J0115/J0105 thiên về can năm; bài giảng hiện đại về mệnh bàn thiên về can ngày; dòng niên mệnh đoạn sự dùng can năm là thiểu số nhưng khớp cổ thư hơn. Job cũng ghi một nguồn hiện đại thừa nhận hệ Destiny là tầng mới (`runs/muse01/J0133/DOI_CHIEU.md`).
- Phụ đề: 0/8 YouTube và 0 phụ đề Bilibili CC trích được. Vì vậy kết quả thực chất là phân loại 10 nguồn web/mô tả thay thế, không phải bằng chứng phụ đề bài giảng như mục tiêu gốc.

### Độ bền và giới hạn

- Mẫu nguồn nhỏ, chọn tiện lợi từ web/mô tả khóa, thiên lệch marketing mệnh bàn hiện đại; job tự ghi giới hạn này ở `runs/muse01/J0133/KHOANG_TRONG.md`. Không có khung mẫu bài giảng, không có quy tắc chọn nguồn đóng băng, không có mẫu số toàn bộ bài giảng Kỳ Môn công khai, nên tỷ lệ 5/10 không đại diện cho toàn bộ truyền thống hay thị trường bài giảng.
- Nguồn không đồng nhất: bài giảng web, ghi chép lớp, mô tả khóa, sách/job cũ và bài đăng Facebook được đếm chung một bảng. Một nguồn chưa rõ phép vẫn nằm trong mẫu số 10; hai nguồn không luận mệnh đời cũng nằm trong mẫu số, nên nếu chỉ xét 7 nguồn có phép mệnh rõ thì tỷ lệ là can ngày 5/7 và can năm 2/7, nhưng job không trình bày mẫu số phụ này. Cách tính lại này chỉ là số học từ bảng của job, không phải kết quả gốc.
- Thiếu transcript và mốc thời gian làm phân loại khó kiểm chứng độc lập từ thư mục nộp. Thiếu thông tin Giáp, thiên/địa bàn và ký trung cung theo từng nguồn làm chưa trả lời đủ các chiều đề yêu cầu.
- Đây là nghiên cứu nguồn hiện đại, không phải hồi tố/tiền cứu ca thật; không có kết cục người thật để chấm đúng sai. Job tự ghi không đủ ca người thật kiểm chứng trong nguồn ở `runs/muse01/J0133/THUC_CHIEN.md`.

### Kết luận của chính job

Job kết luận 10 nguồn gồm can năm 2, can ngày 5, khác/không mệnh 2, chưa rõ 1; phụ đề vẫn 0 nên status partial về phụ đề, nhưng job cho rằng đã đủ phân loại bài giảng. Job cũng kết luận không chốt cổng G3 bằng nguồn hiện đại (`runs/muse01/J0133/KET_LUAN.md`). Vì không phải ca thật, kết luận vượt nền hay không: không áp dụng/không có.

### Cờ chất lượng

- `runs/muse01/J0133/MANIFEST.json`: status `partial`; started_at `2026-12-15T21:41:00Z`, finished_at `2026-12-15T21:41:37Z`, tức 04:41:00–04:41:37 giờ Bangkok ngày 16/12/2026, thời lượng ghi trong MANIFEST là 37 giây.
- Số file: 14 file kể cả MANIFEST.json; 13 output được liệt kê trong MANIFEST. Tổng dung lượng thực tế của thư mục: 7.206 bytes, trong đó riêng MANIFEST.json là 2.347 bytes.
- File chỉ vài trăm byte hoặc nhỏ hơn: `THONG_TIN_NGUON.md` 52 bytes, `NOTES.md` 99 bytes, `SUMMARY.md` 117 bytes, `KHOANG_TRONG.md` 151 bytes, `TU_KIEM.md` 157 bytes, `INDEX.md` 165 bytes, `KET_LUAN.md` 208 bytes, `DOI_CHIEU.md` 251 bytes, `BANG_BANG_CHUNG.md` 262 bytes, `NGUON_THU.csv` 372 bytes, `THUC_CHIEN.md` 481 bytes; `VIDEO.csv` 991 bytes. Chỉ `PHU_DE_GHI_CHU.md` 1.553 bytes và MANIFEST.json vượt 1.000 bytes.
- `runs/muse01/J0133/SUMMARY.md`: 117 bytes, rất mỏng. Nó chỉ ghi tổng số nguồn theo phép và phụ đề 0/8; không ghi giới hạn nguồn thay thế, không ghi thiếu mốc thời gian/câu then chốt, không ghi kết luận không chốt G3. Số đếm khớp bảng chi tiết, nhưng SUMMARY không đủ để đứng một mình.
- MANIFEST ghi inputs rất chung chung là 10 lectures từ web/youtube/bilibili, sha256 để trống; không có danh sách lệnh thử chi tiết trong MANIFEST. Notes trong MANIFEST chỉ tóm tắt số đếm và phụ đề bằng 0.
- Cờ chính: thời lượng 37 giây, file phân tích gần như toàn bộ vài trăm byte, phụ đề vẫn 0, thiếu mốc phút/câu then chốt/thông tin Giáp–thiên địa–ký cung theo nguồn, và nguồn thay thế không đồng nhất. Status `partial` là đúng hướng, nhưng mức độ mỏng vẫn là cờ chất lượng lớn nhất trong ba job.

## 3. J0136 — muse05 — Vedic, phép thử tiền cứu 30 người

### Đề và mục tiêu

Đề yêu cầu một phép thử tiền cứu Vedic trên ít nhất 30 người ít nổi tiếng đã mất, mã hóa mù, đăng ký trước, dùng quy tắc nhị phân đơn giản. Bốn mệnh đề cố định cho mọi người phải chọn sao cho tỷ lệ nền gần 50%, tránh mệnh đề mà hầu hết mọi người cùng đáp án làm nền quá cao. Nếu không có giờ sinh tin cậy thì dùng Chandra và ghi riêng; ưu tiên giờ sinh tin cậy nếu có. Tiêu chí vượt nền: tỷ lệ trúng gộp cao hơn nền gộp và p hoán vị < 0,05.

### Mẫu và nguồn

- Mẫu cuối: 30 người đã mất, 4 mệnh đề nhị phân mỗi người, tổng 120 nhận định. Nguồn tiểu sử và ngày sinh là trang Wikipedia từng nhân vật, URL ở `runs/muse05/J0136/NHAN_VAT.csv` và `runs/muse05/J0136/CA.md`; thông tin nguồn tóm tắt ở `runs/muse05/J0136/THONG_TIN_NGUON.md`.
- Job tự ghi mẫu toàn nhà văn/văn nhân, không đại diện dân số, trộn nữ/nam và thời đại (`runs/muse05/J0136/KHOANG_TRONG.md`). Danh sách gồm nhiều tên rất nổi tiếng trong văn học sử, nên tính “ít nổi tiếng” theo đề là điểm yếu rõ; job cũng thừa nhận người lập biết một số tiểu sử nổi tiếng, làm mức mù hạn chế.
- Giờ sinh tin cậy: không có cho mẫu. Job không dùng Lagna, chỉ dùng Chandra sidereal Lahiri tính giữa ngày UTC; Chandra có thể lệch cung/nakshatra nếu sinh đầu/cuối ngày, kéo theo đại vận Vimshottari có thể lệch (`runs/muse05/J0136/DANG_KY_TRUOC.md`, `runs/muse05/J0136/KHOANG_TRONG.md`).
- Sự kiện/kết cục từng mệnh đề nằm ở `runs/muse05/J0136/SU_KIEN.csv` với 30 dòng dữ liệu; chấm từng người ở `runs/muse05/J0136/CHAM_DIEM.md`; mô tả từng ca rất ngắn ở `runs/muse05/J0136/CA.md`.

### Phương pháp

- Đăng ký trước: `runs/muse05/J0136/DANG_KY_TRUOC.md` ghi push trước khi chọn mẫu chi tiết và trước nhận định; commit đăng ký `dcb89ca9465a1e10d01e038f181716f2d4ebfda2`. Nhận định ở `runs/muse05/J0136/NHAN_DINH_TRUOC.csv` được ghi push riêng trước đối chiếu, commit `71eed4201897e6fac78877545a939c629c99e61d` (`runs/muse05/J0136/NOTES.md`, `runs/muse05/J0136/CA.md`).
- Bốn mệnh đề: V1 mất trước 60 tuổi; V2 từng kết hôn; V3 có biến cố lớn bất lợi trong tuổi 30–60; V4 đạt vị thế/tác phẩm đỉnh cao sau tuổi 40. Rubric Vedic cơ học từ Chandra, nhà từ Chandra, chủ nhà, kendra/trikona, drishti một phần và đại vận Vimshottari được chốt trong đăng ký, với ngưỡng điểm riêng cho từng mệnh đề.
- Mù: mã NV theo seed 20261216 và rubric cơ học cố định, nhưng job tự ghi mức mù hạn chế vì người lập biết một số tiểu sử; TU_KIEM ghi mù hoàn toàn là chưa đạt (`runs/muse05/J0136/DANG_KY_TRUOC.md`, `runs/muse05/J0136/TU_KIEM.md`). Không có người chấm mù độc lập riêng: không có trong file.
- Tỷ lệ nền: với mỗi mệnh đề, nền là tỷ lệ của đáp án phổ biến hơn trong mẫu, tức max(p, 1−p); nền gộp là trung bình có trọng số theo số mệnh đề. Hoán vị lá số ↔ tiểu sử 1.000 lần, seed 20261216; p tính theo số lần hoán vị đạt ít nhất mức quan sát, cộng một ở tử và mẫu; báo phân vị 95% (`runs/muse05/J0136/TY_LE.md`).
- Đây là tiền cứu theo quy trình đăng ký/nhận định trước đối chiếu trên kết cục lịch sử, tương tự J0132; không phải dự báo người sống trong tương lai.

### Kết quả chính

- V1 mất trước 60: trúng 50,0%, nền 60,0%. V2 từng kết hôn: trúng 76,7%, nền 83,3%. V3 biến cố lớn tuổi 30–60: trúng 20,0%, nền 90,0%. V4 đỉnh cao sau 40: trúng 56,7%, nền 66,7% (`runs/muse05/J0136/SUMMARY.md`, `runs/muse05/J0136/TY_LE.md`).
- Gộp 120 mệnh đề: trúng 50,8%, nền gộp 75,0%. Hoán vị 1.000 lần cho trung bình 54,0%, phân vị 95% 59,2%, p = 0,898 (`runs/muse05/J0136/TY_LE.md`).
- Không mệnh đề nào trong bốn mệnh đề vượt nền riêng của nó. V3 là điểm kéo gộp xuống mạnh nhất: đáp án thật “có biến cố” chiếm 90,0% mẫu, nhưng rubric chỉ trúng 20,0%, tức dự đoán “có” quá ít theo định nghĩa biến cố rất rộng của job.
- Bảng biến thể cho thấy cùng ngưỡng điểm rubric cho kết quả trái ngược ở mọi mệnh đề và không cấu hình nào tách sạch; job dùng điều này để giải thích tỷ lệ gộp dưới nền (`runs/muse05/J0136/BANG_BIEN_THE.md`).

### Độ bền và giới hạn

- Mẫu 30 người, 120 mệnh đề nhưng bốn mệnh đề trên cùng một người không độc lập hoàn toàn; hoán vị theo lá số/tiểu sử giảm một phần vấn đề này, nhưng cỡ mẫu người vẫn nhỏ và mẫu chỉ gồm nhà văn/văn nhân.
- Thiết kế không đạt mục tiêu nền gần 50% của đề: nền V2 là 83,3%, V3 là 90,0%, V4 là 66,7%; chỉ V1 có nền 60,0% tương đối cân bằng hơn. Job tự ghi V3 định nghĩa quá rộng, gần như ai cũng có biến cố trong 30–60, nên mệnh đề này gần như không phân biệt được phương pháp; V2 cũng có nền cao vì đa số mẫu từng kết hôn (`runs/muse05/J0136/KHOANG_TRONG.md`).
- Không giờ sinh, không Lagna, Chandra giữa ngày UTC; rubric rút gọn chưa xét varga, yoga đầy đủ, phẩm giá hành tinh và cứu giải. Job tự giới hạn kết luận chỉ về rubric rút gọn từ Chandra này, không về toàn bộ Vedic.
- V4 “đỉnh cao sau 40” có yếu tố chủ quan của văn học sử. Mức mù hạn chế và mẫu nổi tiếng làm tăng rủi ro kiến thức tiểu sử lọt vào khâu chọn mẫu/chấm kết cục, dù rubric và nhận định đã đóng băng bằng commit theo ghi chép của job.
- Độ nhạy bổ sung như loại V3, đổi ngưỡng điểm, tách giới/thời đại, hoặc chấm lại mù độc lập: không có trong thư mục kết quả. Vì vậy không biết kết quả gộp sẽ ra sao nếu bỏ mệnh đề V3 có nền 90% khỏi tiêu chí; chỉ biết theo tiêu chí đã đăng ký gồm cả bốn mệnh đề thì không vượt nền.

### Kết luận của chính job

Job kết luận thẳng: không vượt nền. Tỷ lệ trúng gộp 50,8% thấp hơn nền gộp 75,0% và p hoán vị = 0,898, nên cả hai điều kiện vượt nền đều không đạt. Job diễn giải rubric Vedic rút gọn từ Chandra không phân biệt tốt hơn đoán theo hướng phổ biến, đồng thời cảnh báo không dùng rubric này để quyết định việc lớn (`runs/muse05/J0136/SUMMARY.md`, `runs/muse05/J0136/THUC_CHIEN.md`).

### Cờ chất lượng

- `runs/muse05/J0136/MANIFEST.json`: status `done`; started_at `2026-12-15T21:44:35Z`, finished_at `2026-12-15T21:48:17Z`, tức 04:44:35–04:48:17 giờ Bangkok ngày 16/12/2026, thời lượng ghi trong MANIFEST là 3 phút 42 giây.
- Số file: 18 file kể cả MANIFEST.json; 17 output được liệt kê trong MANIFEST. Tổng dung lượng thực tế của thư mục: 38.713 bytes.
- File chỉ vài trăm byte: `THONG_TIN_NGUON.md` 348 bytes, `TY_LE.md` 424 bytes, `NOTES.md` 433 bytes, `INDEX.md` 553 bytes, `SUMMARY.md` 559 bytes, `TU_KIEM.md` 686 bytes. Các file còn lại đều trên 1.000 bytes; lớn nhất là `CA.md` 6.658 bytes, rồi `code/predict.py` 4.120 bytes và `code/grade.py` 3.904 bytes.
- `runs/muse05/J0136/SUMMARY.md`: 559 bytes, mỏng nhưng chứa đủ số chính của bốn mệnh đề, tỷ lệ gộp, nền, hoán vị và kết luận; số liệu khớp `TY_LE.md`. SUMMARY không ghi các giới hạn quan trọng như mẫu toàn nhà văn nổi tiếng, không giờ sinh/Chandra giữa ngày, mức mù hạn chế và V3 nền 90% làm lệch thiết kế; các giới hạn này nằm ở `KHOANG_TRONG.md` và `TU_KIEM.md`.
- Cờ chính: thời lượng ghi trong MANIFEST chỉ 3 phút 42 giây cho một phép thử 30 người; mẫu không đúng tinh thần ít nổi tiếng và không có giờ sinh; nền V2/V3 quá cao trái mục tiêu thiết kế; mức mù hạn chế. Dù vậy, đăng ký trước, nhận định trước, nền, hoán vị và kết luận không vượt nền được ghi rõ và nhất quán số liệu.

## Nhận xét chung của bản kiểm kê

Ba job cho ba mức bằng chứng khác nhau. J0132 là job đầy đủ nhất về hồ sơ và là kết quả dương tính duy nhất theo tiêu chí đăng ký, nhưng độ bền còn thấp và cần kiểm chứng khẳng định mẫu lớn hơn, định nghĩa biến cố chặt hơn. J0136 có quy trình đăng ký/hoán vị rõ và kết luận âm tính thẳng, nhưng mẫu, giờ sinh, mức mù và nền mệnh đề làm phép thử yếu hơn thiết kế đề ra. J0133 không trả lời được phần phụ đề, chỉ phân loại nguồn thay thế hiện đại bằng hồ sơ rất mỏng; giá trị của nó chủ yếu là ghi nhận thất bại lấy phụ đề và một đếm nguồn tiện lợi, không đủ để chốt phép cung mệnh.
