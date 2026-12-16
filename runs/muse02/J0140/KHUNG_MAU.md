# J0140 — KHUNG_MAU (khung mẫu cho kiểm chứng khẳng định U2)

File này chốt khung mẫu và số đếm đủ điều kiện cho phép kiểm chứng khẳng định U2, kèm danh sách loại trừ. Số liệu chi tiết ở `KHUNG_MAU.csv`. J0140 không chọn mẫu, không lập lá số mẫu mới và không thu biến cố đời; mọi số đếm chỉ dựa trên tên + năm sinh/năm mất trên trang danh sách và sự hiện diện của ngày sinh đầy đủ ở infobox/dòng đầu trang cá nhân.

## Tiêu chuẩn đủ điều kiện theo năm

Người đủ điều kiện theo năm là người có năm sinh từ 1850 trở đi và năm mất trước 2026-01-01 ghi trên trang danh sách, có bài tiểu sử riêng. Mục chỉ ghi năm mất mà không ghi năm sinh trên danh sách tính là không đủ điều kiện theo năm — cách đếm thận trọng, vì khâu duyệt thật có thể xác minh năm sinh ở trang cá nhân. Người trùng mục trong cùng danh sách được khử trùng theo tên chuẩn hóa khi đếm người duy nhất. Số đếm thực hiện ngày 16/12/2026 trên Wikipedia tiếng Anh; Wikipedia thay đổi liên tục nên đề chạy thật phải chốt ngày chụp danh sách hoặc lưu bản chụp trong đăng ký của đề đó.

## Bốn khung chính và hai khung dự phòng

| Khung | Trang danh sách | Đủ điều kiện theo năm | Lát cắt ngày sinh | Trùng loại trừ chắc | Sau loại trừ | Ước lượng qua lọc (Wilson 95% cận dưới) |
|---|---|---|---|---|---|---|
| F1 Nữ toán học | List of women in mathematics | 582 | 15/19 | 3 | 579 | khoảng 328 |
| F2 Nhà thiên văn | List of astronomers, riêng mục Brief alphabetical list (904 mục) | 362 | 19/20 | 3 | 359 | khoảng 274 |
| F3 Nữ nhạc sĩ | List of women composers by name | 841 | 19/20 | 0 | 841 | khoảng 642 |
| F4 Đại kiện tướng cờ vua | List of chess grandmasters, bảng Grandmasters | 260 | 259/260 có ngày đầy đủ ngay trên bảng | 9 | 251 | khoảng 246 |
| R1 Nhà thực vật học (dự phòng) | List of botanists | 214 | 16/20 | 1 | 213 | khoảng 124 |
| R2 Nhà toán học (dự phòng) | 26 trang Wikipedia:WikiProject Mathematics/List of mathematicians (A–Z); riêng chữ A | 191 (chữ A) | 18/20 | 0 | 191 | khoảng 134 (chữ A) |

URL từng trang nằm trong `KHUNG_MAU.csv`. Khung F2 chỉ dùng danh sách Brief alphabetical list, không dùng bảng Notable astronomers và không dùng mục Others của cùng trang. Một ca trong lát cắt F2, Charles Hitchcock Adams, là trang chuyển hướng sang bài của con trai ông nên không đạt tiêu chuẩn bài riêng; lát cắt đúng là 19/20. Khung R2 duyệt theo thứ tự trang chữ cái A→Z rồi theo thứ tự mục trên trang; người xuất hiện ở nhiều trang chữ cái chỉ tính một lần ở lần xuất hiện đầu tiên.

Sau loại trừ và sau khi áp tỷ lệ ngày sinh của lát cắt theo cận dưới Wilson 95%, cả sáu khung đều còn trên 40 người qua lọc và đủ cho cả hai phương án cỡ mẫu (25 người mỗi khung cho n = 100, 30 người mỗi khung cho n = 120). Số phải duyệt A→Z ước lượng cao nhất khoảng 54 người (F1, phương án 30 người). Đây là ước lượng: lát cắt là 20 người đầu bảng chữ cái, có thể lệch so với toàn khung, và sàn độ dày nghề nghiệp ở khâu duyệt thật sẽ làm số duyệt thực tế cao hơn.

Trùng chéo giữa bốn khung chính trong bể đủ điều kiện là đúng 1 người: Dorothy Geneva Styles, giữa F1 và F3. Quy tắc khử trùng chéo trong đăng ký: duyệt khung theo thứ tự F1 → F2 → F3 → F4; người đã chọn ở khung trước bị loại ở khung sau với lý do trùng khung trước. Khung R2 chồng lấn 16 người đủ điều kiện với F1; nếu R2 kích hoạt, quy tắc khử trùng chéo áp dụng đầy đủ.

## Loại trừ

Mọi người đã dùng ở J0084, J0107, J0117, J0123 và J0132 đều bị loại khỏi mẫu khẳng định. Danh sách tên đầy đủ theo từng đề, lấy từ file NHAN_VAT.csv của đề đó:

- **J0084 (15)** — `runs/muse02/J0084/NHAN_VAT.csv`: Ho Chi Minh; Vo Nguyen Giap; Phan Boi Chau; Phan Chau Trinh; Ton Trung Son; Tuong Gioi Thach; Mao Trach Dong; Dang Tieu Binh; Napoleon Bonaparte; Abraham Lincoln; Winston Churchill; Charles de Gaulle; Mahatma Gandhi; Indira Gandhi; Nelson Mandela.
- **J0107 (24)** — `runs/muse02/J0107/NHAN_VAT.csv`: Martin Luther King Jr.; Anne Frank; Salvador Dali; Simone de Beauvoir; Ernest Hemingway; Charles Darwin; John F. Kennedy; Vincent van Gogh; Edith Piaf; Walt Disney; Franklin D. Roosevelt; Amelia Earhart; Sigmund Freud; Elvis Presley; Queen Victoria; Richard Nixon; Greta Garbo; Audrey Hepburn; Eleanor Roosevelt; Diana Princess of Wales; Josephine Baker; Frida Kahlo; Bruce Lee; Judy Garland.
- **J0117 (27)** — `runs/muse02/J0117/NHAN_VAT.csv`: Valentin Arbakov; Đặng Vũ Hỷ; Ardiansyah; Ashot Anastasian; Marian Ewurama Addy; Đặng Văn Ngữ; Vladimir Antoshin; Nora Lilian Alcock; Konstantin Aseev; Claudia Alexander; Georgy Agzamov; Betsy Ancker-Johnson; June Almeida; Janaki Ammal; Đặng Văn Chung; Hoàng Tích Trí; Hồ Đắc Di; Đỗ Xuân Hợp; Đào Duy Anh; Giuseppina Aliverti; Đinh Văn Thắng; Boško Abramović; Mary Ainsworth; Vladimir Alatortsev; András Adorján; Đặng Thai Mai; Fay Ajzenberg-Selove.
- **J0123 (24)** — `runs/muse05/J0123/NHAN_VAT.csv`: Ada Lovelace; Florence Nightingale; Emily Dickinson; Louisa May Alcott; Clara Barton; Mary Cassatt; Lise Meitner; Emmy Noether; Rosalind Franklin; Georgia O'Keeffe; Simone de Beauvoir; Hannah Arendt; Sylvia Plath; Elizabeth Bishop; Alan Turing; Kurt Gödel; John von Neumann; Ludwig Wittgenstein; Franz Kafka; Vincent van Gogh; Edvard Munch; Nikola Tesla; Gregor Mendel; Charles Babbage.
- **J0132 (30)** — `runs/muse02/J0132/NHAN_VAT.csv`: Alvar Aalto; Gerard Pieter Adolfs; Fanny Blankers-Koen; Tori Bowie; Rodolfo Saglimbeni; David Adler; Gisela Birkemeyer; Yelisaveta Bagriantseva; Audrey Brown; Richard Abbott; Christopher Alexander; William van Alen; Marlene Ahrens; Franco Albini; Max Abramovitz; Angela Bailey; Dorothy Brookshaw; Walter W. Ahlschlager; Colette Besson; Esther Brand; Charles N. Agree; Karin Balzer; Gert Hofbauer; Lillian Board; Iolanda Balaș; Harriet Bland; Jane Bell; Wilhelmina von Bremen; Irwin Hoffman; Herma Bauma.

Khớp loại trừ bằng script trên 203 tên chuẩn hóa của danh sách loại trừ rộng hơn (mục 3.3 đăng ký J0132 cộng NHAN_VAT của J0117/J0132) cho số trùng chắc chắn trong bể đủ điều kiện: F1 trùng 3 (Emmy Noether, Katherine Johnson, Maryam Mirzakhani); F2 trùng 3 (Albert Einstein, Stephen Hawking, Vera Rubin); F3 trùng 0; F4 trùng 9 (Boško Abramović, András Adorján, Georgy Agzamov, Vladimir Alatortsev, Ashot Anastasian, Vladimir Antoshin, Valentin Arbakov, Ardiansyah, Konstantin Aseev); R1 trùng 1 (Janaki Ammal); R2 trùng 0. Hai ca dễ nhầm được phân xử rõ: Jean E. Rubin (nữ toán học) không thuộc loại trừ — Rubin bị loại là Vera Rubin; Helen C. Rockefeller (nữ nhạc sĩ) không thuộc loại trừ — Rockefeller bị loại là John D. Rockefeller. Đề chạy thật phải dùng danh sách loại trừ bằng tên đầy đủ như trên cộng các danh sách còn lại của mục 3.3 J0132, không dùng mục chỉ ghi họ.

## Quy tắc duyệt khi chạy thật

Sắp theo họ A→Z theo tên hiển thị trên danh sách; duyệt lần lượt; lấy người thỏa tiêu chuẩn chung trong đăng ký (đã mất trước 2026-01-01, sinh từ 1850, ngày sinh đầy đủ kèm URL, bài tiểu sử riêng, sàn độ dày nghề nghiệp ít nhất ba mốc có năm, không thuộc loại trừ, không trùng khung trước); bỏ qua và ghi lý do người không thỏa. Dừng khi đủ số người của khung; khung cạn trước khi đủ thì bù từ khung dự phòng theo thứ tự R1 rồi R2 và ghi rõ. Khâu chọn mẫu chỉ xác minh dữ kiện sinh và sàn độ dày nghề nghiệp, không thu biến cố đời.

## Giới hạn

Lát cắt ngày sinh là 20 người đầu bảng chữ cái nên có thể lệch hệ thống so với toàn khung; cận dưới Wilson xử lý sai số lấy mẫu nhưng không xử lý lệch hệ thống này. "Không có ngày sinh đầy đủ" chỉ nghĩa là không thấy ở infobox/dòng đầu Wikipedia; khâu duyệt thật được phép dùng nguồn ngoài Wikipedia cho ngày sinh kèm URL nên tỷ lệ qua lọc thật có thể cao hơn lát cắt. Khớp loại trừ dựa trên tên chuẩn hóa; người dùng bút danh hoặc đổi họ có thể sót, và lượt quét lỏng không thấy dấu hiệu sót nhưng không chứng minh được vắng mặt tuyệt đối. Số đếm là số trên danh sách tại ngày 16/12/2026.
