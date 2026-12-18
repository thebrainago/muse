# TỔNG HỢP — J0171

## Bộ quy tắc gồm những gì

Bộ đầu ra hệ thống hóa Tử Vi Đẩu Số cổ điển thành ba lớp dùng cùng nhau:

1. **Lớp tính toán** (`code/tuvi_core.py`): an cung Mệnh/Thân theo tháng âm và giờ; định cục theo can năm và cung Mệnh (ngũ hổ độn + nạp âm); an Tử Vi theo cục và ngày; vòng 14 chính tinh (vòng Tử Vi nghịch, vòng Thiên Phủ thuận đối xứng qua trục Dần–Thân); bảng Tứ Hóa theo can năm; an 14 phụ tinh quan trọng; tam phương tứ chính; khởi đại hạn, tiểu hạn, lưu niên và sao lưu. Lớp này được kiểm bằng 37 ca tự tính tay trong `code/test_tuvi_core.py`, tất cả đạt.
2. **Lớp luật** (`rules.json`, `RULEBOOK.md`, `BANG_TU_HOA.csv`): 98 luật chuẩn hóa theo bảy nhóm — chính tinh 22, phụ tinh 16, Tứ Hóa 14, tam phương tứ chính 8, cách cục 16, cung 12, hạn 10. Mỗi luật có điều kiện logic trên lá số, kết luận, lĩnh vực, điều kiện phá cách, nguồn cổ thư kèm thiên/mục, mức tin cậy nguồn, cờ kiểm định bằng code và mã giả. 90/98 luật kiểm định được bằng code; 94/98 luật bám thiên/mục cổ thư đã đối chiếu, 4/98 là diễn giải kiến thức chung.
3. **Lớp minh họa** (`DEMO_AP_DUNG.md`): ba lá số lập từ ngày giờ tự tạo (không phải người thật), mỗi lá số áp toàn bộ luật kiểm định được bằng code, liệt kê luật trúng điều kiện kèm điều kiện phá cần kiểm tra, và minh họa hạn ở tuổi mụ 35 với một năm lưu niên tự tạo. Số luật trúng: lá số A 33, lá số B 30, lá số C 30.

## Hệ thống luận đoán rút ra từ cổ thư

Thứ tự luận chuẩn của bộ quy tắc, bám mạch cổ thư (Cốt Tủy Phú: "Tiên minh cách cục, thứ khán chúng tinh" — trước rõ cách cục, sau xem các sao; đồng thời "Đệ nhất tiên khán Phúc Đức, tái tam tế khảo Thiên Di, phân đối cung chi thể dụng, định tam hợp chi nguyên lưu"):

1. **Chính tinh thủ Mệnh và miếu hãm** định tính cách cốt lõi và trần thành tựu: sao đắc địa thì phát huy mặt cát, hãm địa thì mặt hung trội. Thái Dương, Thái Âm phải xét thêm sáng/tối theo vị trí ngày đêm; Nhật Nguyệt phản bối là điều cổ thư kiêng nhất.
2. **Tam phương tứ chính** quyết định mức phát huy: cát tinh hội chiếu tam hợp và đối cung thì chính tinh được trợ; sát tinh hội chiếu thì bị phá. Mệnh vô chính diệu mượn sao đối cung; giáp cung tạo thế kẹp cát hoặc kẹp hung.
3. **Phụ tinh** là lớp trợ lực và sát khí: Tả Hữu, Xương Khúc, Khôi Việt, Lộc Tồn, Thiên Mã trợ cát; Kình Đà Hỏa Linh Không Kiếp gây hình thương, đột biến, hư hao — nhưng sát tinh đắc địa được chế hóa thì thành uy quyền.
4. **Tứ Hóa** là lớp biến hóa theo can năm: Lộc chủ phúc tài, Quyền chủ quyền lực, Khoa chủ danh tiếng, Kỵ chủ chấp trước trắc trở. Luận hóa phải kèm sao hóa miếu hãm và cung hóa nhập/xung chiếu; Khoa Quyền Lộc củng tam phương là quý cách mạnh; Hóa Kỵ đắc địa giảm hung.
5. **Cách cục** là tổ hợp thành thế: Quân Thần Khánh Hội, Tử Phủ Triều Viên, Cơ Nguyệt Đồng Lương, Sát Phá Tham, Lộc Mã giao trì, Hỏa Tham/Linh Tham, Mệnh Vô Chính Diệu, Cự Cơ Mão Dậu, Nhật Lệ Trung Thiên, Nguyệt Lãng Thiên Môn, Thạch Trung Ẩn Ngọc, Phủ Tướng Triều Viên, Thất Sát Triều Đẩu, Nhật Nguyệt Tịnh Minh, Minh Châu Xuất Hải. Mỗi cách có điều kiện phá cách riêng; cách thành mà bị sát tinh, Không Kiếp, Hóa Kỵ xung phá thì phải giảm kết luận.
6. **Mười hai cung** luận từng phương diện đời sống (hôn nhân ở Phu Thê, tài lộc ở Tài Bạch, sức khỏe ở Tật Ách, sự nghiệp ở Quan Lộc, thọ và phúc ở Phúc Đức...), mỗi cung xét sao thủ cung cộng tam phương tứ chính của cung đó.
7. **Hạn** luận ba lớp: đại hạn 10 năm định nền, tiểu hạn và lưu niên định ứng kỳ năm; mệnh – thân – hạn tương hỗ. Hạn gặp Lộc Quyền Khoa thì phát, gặp Kỵ và sát tinh, Không Kiếp thì trắc trở.

## Ba lá số minh họa cho thấy gì

- **Lá số A** (18/1 Giáp Tý, giờ Ngọ, nam): Tử Vi và Thiên Phủ đồng cung Mệnh tại Thân, hội Tả Phù, Văn Xương, Hữu Bật, Văn Khúc, Hóa Lộc nhập Quan Lộc, song Lộc hội chiếu — trúng Tử Phủ đồng cung, Tử Phủ Triều Viên, Phủ Tướng Triều Viên, Nhật Nguyệt Tịnh Minh, Lộc Mã giao trì. Đây là mẫu lá số quý phú song toàn theo cổ thư, nhưng Hỏa Tinh đồng cung Mệnh là điểm phá cần kiểm tra.
- **Lá số B** (8/1 Giáp Tý, giờ Tý, nữ): Thiên Đồng Thiên Lương thủ Mệnh, Thiên Cơ Thái Âm hội chiếu — trúng Cơ Nguyệt Đồng Lương cách, Lộc Mã giao trì. Mẫu lá số văn nhã phúc hậu, hợp công chức giáo dục.
- **Lá số C** (4/1 Giáp Tý, giờ Tý, nam): Tham Lang thủ Mệnh gặp Hỏa Tinh, Thất Sát Phá Quân hội chiếu — trúng Sát Phá Tham và Hỏa Tham cách. Mẫu lá số khai sáng, phát bạo, đời nhiều biến động.

Demo chỉ chứng minh luật chạy nhất quán trên lá số và điều kiện mã hóa đúng ý luật; nó không kiểm chứng luận đoán Tử Vi trên người thật.

## Giới hạn của bộ quy tắc

Bộ quy tắc chỉ gồm giáo lý cổ điển của hệ Toàn Thư và các phú đi kèm, không gồm phi tinh/tự hóa của các phái sau này, không gồm đầy đủ vòng sao lưu (Trường Sinh, Bác Sĩ, Tuế Kiến...), và bảng miếu hãm mới rút gọn ba mức. Chi tiết khoảng trống và hướng bổ sung ở `KHOANG_TRONG.md`. Nguồn và mức đối chiếu ở `NGUON.md`.
