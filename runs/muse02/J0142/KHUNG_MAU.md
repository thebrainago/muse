# J0142 — KHUNG_MAU (khung ứng viên cho lặp lại mệnh đề thọ trên 70)

File này chốt khung ứng viên cho phép lặp lại mệnh đề thọ trên 70. Danh sách ứng viên ở `KHUNG_MAU.csv`: **134 người**, gồm **123 mức AA** và **11 mức A** theo Rodden Rating. Mỗi dòng gồm mã ứng viên, tên, ngày sinh, giờ sinh, nơi sinh, mức tin cậy giờ sinh và URL trang Astro-Databank. Khung không ghi ngày mất, năm mất hay tuổi mất; tình trạng đã mất được xác nhận ở khâu lập khung qua danh mục năm mất của Astro-Databank và kiểm chứng độc lập một số ca, nhưng không thông tin nào về thời điểm mất được đưa vào file này để khâu sinh dự đoán không chạm vào kết cục.

## Nguồn và cách lập khung

Nguồn duy nhất là Astro-Databank (astro.com), truy cập ngày 16/12/2026 qua MediaWiki API của trang: danh sách trang lấy từ các danh mục năm mất của Astro-Databank, dữ kiện sinh trích từ trường dữ kiện sinh trong trang cá nhân (ngày giờ sinh, nơi sinh, mức Rodden Rating). Tiêu chuẩn vào khung: đã mất; sinh từ 1850 trở đi; ngày sinh đầy đủ ngày/tháng/năm; giờ sinh cụ thể; nơi sinh ghi rõ; mức tin cậy AA (giấy khai sinh/hồ sơ sinh) hoặc A (giờ do chính người đó hoặc người thân trích dẫn). Mức B, C, DD, X bị loại. Khung xếp theo họ A→Z và đánh mã UV001–UV134 để đề chạy thật duyệt theo đúng thứ tự này.

Phân bố năm sinh của khung: thập niên 1850 có 4 người, 1860 có 6, 1870 có 16, 1880 có 15, 1890 có 14, 1900 có 17, 1910 có 6, 1920 có 28, 1930 có 13, 1940 có 10, 1950 có 3, 1970 có 1, 1980 có 1. Khung lệch về người sinh trước 1950 vì dữ kiện AA của người sinh muộn hơn thường thuộc người còn sống; đây là lệch khung đã biết và đề chạy thật phải báo phân tầng theo khoảng năm sinh như đăng ký yêu cầu. Giờ sinh tròn giờ chẵn chiếm 63/134 ca — giấy khai sinh lịch sử thường ghi giờ tròn — nên đăng ký gắn cờ giờ tròn và báo cáo phân tầng loại ca giờ tròn như phân tích phụ.

## Loại trừ

Khung đã loại toàn bộ người thuộc các danh sách sau, khớp bằng tên chuẩn hóa (bỏ dấu, bỏ dấu câu) và kiểm tay ca trùng họ:

- **J0086 (15)** — `runs/muse04/J0086/NHAN_VAT.csv`: Mahatma Gandhi; Jawaharlal Nehru; Indira Gandhi; Rabindranath Tagore; Swami Vivekananda; Albert Einstein; Steve Jobs; Marilyn Monroe; John Lennon; Ho Chi Minh; Napoleon Bonaparte; Abraham Lincoln; Marie Curie; Muhammad Ali; Margaret Thatcher.
- **J0109 (24)** — `runs/muse03/J0109/NHAN_VAT.csv`: Elvis Presley; James Dean; Bruce Lee; Audrey Hepburn; Elizabeth Taylor; Grace Kelly; Diana Spencer; Michael Jackson; Whitney Houston; Kurt Cobain; Jim Morrison; Janis Joplin; Jimi Hendrix; Bob Marley; David Bowie; Prince; Robin Williams; Heath Ledger; John F. Kennedy; Martin Luther King Jr.; Frida Kahlo; Sylvia Plath; Amelia Earhart; Sigmund Freud.
- **J0111 (23)** — `runs/muse04/J0111/NHAN_DINH_TRUOC.csv`: 15 ca J0086 cộng Nikola Tesla; Charlie Chaplin; Pablo Picasso; Frida Kahlo; Barack Obama; Walt Disney; Bruce Lee; Diana, Princess of Wales.
- **J0121 (24)** — `runs/muse04/J0121/NHAN_VAT.csv`: Ada Lovelace; Florence Nightingale; Helen Keller; Amelia Earhart; Virginia Woolf; Agatha Christie; Simone de Beauvoir; Hannah Arendt; Ella Fitzgerald; Billie Holiday; Janis Joplin; Sylvia Plath; Alan Turing; Charles Darwin; Sigmund Freud; Carl Jung; Vincent van Gogh; Oscar Wilde; Franz Kafka; James Joyce; Ernest Hemingway; F. Scott Fitzgerald; Louis Armstrong; Duke Ellington.
- **J0136 (30)** — `runs/muse05/J0136/NHAN_VAT.csv`: Mary Shelley; Charlotte Brontë; Emily Brontë; George Eliot; Christina Rossetti; Edith Wharton; Willa Cather; Gertrude Stein; Katherine Mansfield; Zora Neale Hurston; Pearl S. Buck; Dorothy Parker; Margaret Mitchell; Daphne du Maurier; Simone Weil; Herman Melville; Fyodor Dostoevsky; Leo Tolstoy; Anton Chekhov; Joseph Conrad; W. B. Yeats; Rainer Maria Rilke; Thomas Mann; Hermann Hesse; James Joyce; T. S. Eliot; William Faulkner; Ernest Hemingway; George Orwell; Albert Camus.

Năm danh sách trên khử trùng còn 93 tên chuẩn hóa duy nhất; khớp với 134 ứng viên cho 0 trùng khớp đầy đủ. Ca trùng họ duy nhất cần kiểm tay là Eugene Gordon Lee so với Bruce Lee — hai người khác nhau, giữ lại. Danh sách J0099 nêu trong đề J0142 không có trong repo đầu vào tại commit J0142 dùng; `runs/muse04/J0111/TU_KIEM.md` ghi tám ca mới của J0111 không trùng danh sách J0099. Đề chạy thật phải đối chiếu thêm danh sách J0099 nếu chủ việc cung cấp trước khi chọn mẫu.

## Đủ cho cỡ mẫu 100 hay không

Khung có 134 ứng viên, vượt mục tiêu 100. Đề chạy thật duyệt theo họ A→Z, loại người không thỏa tiêu chuẩn chi tiết ở khâu duyệt (ngày sinh tranh cãi không phân xử được, giờ sinh không xác minh được ở nguồn thứ hai khi cần, trùng J0099 nếu danh sách được cung cấp), và dừng khi đủ 100. Biên dự phòng là 34 người; nếu loại ở khâu duyệt vượt biên này, đăng ký cho phép bổ sung ứng viên từ cùng nguồn Astro-Databank theo cùng tiêu chuẩn và thứ tự duyệt, ghi rõ phần bổ sung. J0142 không khẳng định cả 134 ứng viên đều qua được khâu duyệt chi tiết của đề chạy thật.

## Kiểm chứng độc lập đã làm

Ba ca được kiểm chứng chéo ngoài Astro-Databank ở khâu lập khung: Patricia Highsmith (sinh 19/01/1921, 03:45, Fort Worth, mức AA), Rod Serling (sinh 25/12/1924, 03:07, Syracuse, mức AA) và George Hammack (sinh 13/02/1948, 00:35, Lake Providence, mức A) đều khớp ngày giờ nơi sinh với nguồn độc lập; Bernard Logue và Joan Sebastian được xác nhận đã mất qua cáo phó/nguồn công khai độc lập. Kiểm chứng này chỉ xác nhận tình trạng đã mất và dữ kiện sinh, không ghi thời điểm mất vào khung.

## Giới hạn

Dữ kiện sinh lấy từ Astro-Databank tại ngày 16/12/2026; trang có thể được cập nhật sau đó, nên đề chạy thật phải chốt ngày chụp hoặc lưu bản chụp của từng trang ứng viên được chọn. Mức AA/A là phân loại nguồn của Astro-Databank, không phải bảo đảm giờ sinh đúng tuyệt đối; giờ tròn và giờ ghi theo giờ địa phương lịch sử là nguồn sai số Lagna chính, và đăng ký xử lý bằng phân tầng độ nhạy ±30 phút. Khung lệch về châu Âu và Bắc Mỹ vì độ phủ của Astro-Databank; kết luận của phép lặp lại chỉ áp dụng cho quần thể ứng viên dạng này, không tự động mở rộng cho mọi quần thể. Khâu lập khung dùng danh mục năm mất để xác nhận đã mất; thông tin đó không được truyền sang khâu sinh dự đoán ngoài cờ đã mất.
