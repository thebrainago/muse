# KHOẢNG TRỐNG — J0171

Bộ quy tắc đạt mục tiêu số lượng (98 luật, mỗi nhóm ≥ 6 luật) nên không có nhóm nào thiếu luật. Các khoảng trống dưới đây là giới hạn về độ sâu và độ đối chiếu nguồn, ghi rõ để người dùng không hiểu bộ quy tắc đầy đủ hơn thực tế.

## 1. Nguồn chưa tra trực tiếp

- **《斗數宣微》 (Đẩu Số Tuyên Vi)**: chưa truy cập trực tiếp bản văn. Phần hạn dựa trên các thiên hạn của Toàn Thư quyển hai và quyển ba đã xác nhận qua mục lục Wikisource, cộng diễn giải kiến thức chung. Không có trích dẫn nào ghi là của Tuyên Vi. Hướng bổ sung: tra bản Tuyên Vi trên thư viện số công cộng, đối chiếu các thiên luận hạn, rồi nâng các luật nhóm `han` hiện dựa vào Toàn Thư lên mức đối chiếu Tuyên Vi nếu trùng khớp.
- **《諸星問答論》 từng câu hỏi đáp**: đã xác nhận cấu trúc và danh mục câu hỏi qua mục lục Wikisource, nhưng chưa đọc toàn văn từng câu trả lời để đối chiếu từng tính chất sao. Tóm tắt tính chất sao trong bộ quy tắc bám cấu trúc này và 《形性賦》, 《太微賦》, 《骨髓賦》 đã đọc bản văn, câu chữ là diễn giải tự viết.
- **Các thiên quyển hai về an sao** (〈安大限訣〉, 〈安小限訣〉, 〈安流祿流羊流陀訣〉, 〈定金木水火土局〉, 〈安紫微天府圖〉): đã xác nhận tồn tại qua mục lục; thuật toán cài đặt theo quy tắc kinh điển phổ biến và kiểm bằng ca tính tay, chưa đối chiếu từng câu quyết an sao với bản văn quyển hai.

## 2. Bảng miếu hãm chưa đầy đủ năm mức

- `tuvi_core.MIEU_HAM` mới rút gọn ba mức (miếu, vượng, hãm; còn lại là bình hòa) cho 14 chính tinh. Truyền thống 《十二宮廟旺落陷圖》 phân năm mức (miếu, vượng, đắc địa, bình hòa, hãm địa) theo từng cung và từng sao, và có khác biệt nhỏ giữa các bản chép. Hướng bổ sung: nhập bảng năm mức đầy đủ từ bản đồ cổ, tách "đắc địa" khỏi "bình hòa", và ghi nguồn từng ô.
- Miếu hãm của phụ tinh (ví dụ Kình Dương đắc địa tại tứ mộ) mới ghi trong luật dạng điều kiện cung, chưa có bảng miếu hãm phụ tinh riêng trong code.

## 3. Khác biệt trường phái chưa giải quyết dứt điểm

- **Tứ Hóa can Mậu, Canh, Nhâm**: bộ quy tắc dùng bảng Toàn Thư làm mặc định và ghi biến thể trong `BANG_TU_HOA.csv`. Chưa có căn cứ bản văn đủ mạnh trong lần làm việc này để phán quyết biến thể nào "đúng" hơn; người dùng thuộc phái khác cần thay bảng trong `tuvi_core.TU_HOA`.
- **Hỏa Tinh/Linh Tinh chiều đếm**: code đếm Hỏa thuận, Linh nghịch tới giờ sinh. Một số truyền thống đếm cả hai thuận. Vị trí Linh Tinh vì vậy có thể lệch ở một số giờ sinh so với phái đếm thuận. Hướng bổ sung: thêm cờ trường phái vào `an_phu_tinh` để chọn chiều đếm Linh.
- **Tuổi khởi đại hạn và tuổi mụ/tuổi dương**: code dùng tuổi mụ và tuổi khởi bằng số cục theo cổ thư. Khi áp cho người thật cần quy đổi ngày dương sang âm lịch và tuổi mụ; bộ quy tắc không cài lịch âm dương chuyển đổi (demo dùng thẳng ngày âm tự tạo).

## 4. Nội dung cổ điển chưa hệ thống hóa

- **Phi tinh, tự hóa, hóa kỵ của cung** (cung can phi hóa): thuộc phát triển của các phái sau Toàn Thư, ngoài phạm vi cổ thư đề bài nêu; chưa đưa vào luật.
- **Vòng sao lưu đầy đủ**: mới cài vòng Thái Tuế ở mức luật và Lưu Lộc/Kình/Đà, Tứ Hóa lưu niên trong demo. Chưa cài vòng Trường Sinh 12 sao, vòng Bác Sĩ, vòng Tuế Kiến đầy đủ, sao lưu niên chi tiết (Lưu Xương Khúc, Lưu Khôi Việt...) và hạn đồng hạn (đại hạn trùng tiểu hạn/lưu niên) ở mức luật riêng.
- **Sao tạp diệu**: chưa hệ thống hóa Thiên Hình, Thiên Diêu, Hồng Loan, Thiên Hỷ, Thiên Khốc, Thiên Hư, Thiên Thương, Thiên Sứ, Tam Thai, Bát Tọa, Ân Quang, Thiên Quý, Thai Phụ, Phong Cáo, Thiên Tài, Thiên Thọ, Long Trì, Phượng Các, Giải Thần, Thiên Vu, Thiên Nguyệt... Các sao này có trong 《諸星問答論》 phần cuối nhưng ngoài danh mục phụ tinh đề bài yêu cầu.
- **Nữ mệnh chi tiết**: 《女命骨髓賦》 đã đọc bản văn và một số ý đã vào luật (Phủ Tướng nữ mệnh, Lộc Tồn nữ mệnh), nhưng chưa có nhóm luật riêng cho nữ mệnh theo quan niệm cổ thư; các lời cổ thư về nữ mệnh mang bối cảnh xã hội xưa, khi dùng cần diễn giải lại cẩn thận.
- **Cách cục mở rộng**: mới hệ thống hóa 16 cách cục. Cổ thư còn nhiều cách trong 《定富局》, 《定貴局》, 《定雜局》 (Nhật Nguyệt giáp tài, Tài Ấn giáp Lộc, Mã Đầu đới kiếm, Khoa Minh Lộc Ám, Kim Dư Phù Giá...) chưa thành luật riêng; một phần đã nằm trong điều kiện phá/cát của các luật hiện có.
- **Luận cung chi tiết theo sao**: luật nhóm `cung` mới ở mức ý nghĩa cung + cát sát điển hình. Chưa có luật riêng cho từng chính tinh tại từng cung chức năng (ví dụ Vũ Khúc tại Tài Bạch, Thái Âm tại Điền Trạch) ở dạng tổ hợp sao–cung đầy đủ 14 × 12.

## 5. Luật chưa kiểm định được bằng code

8/98 luật có `kiem_dinh_duoc_bang_code = false` vì là nguyên tắc định tính hoặc tổng hợp nhiều lớp, gồm: bốn luật ý nghĩa Tứ Hóa (Hóa Lộc/Quyền/Khoa/Kỵ chủ...), luật sát tinh đắc địa chế hóa, luật hội chiếu đủ bộ sao thành cách (nguyên tắc phương pháp), luật tam hạn tương hợp và luật mệnh–thân–hạn tương hỗ. Các luật này vẫn có `ma_gia_code` mô tả cách kiểm tra thủ công. Hướng bổ sung: định lượng hóa mức chế hóa và mức hợp ba lớp hạn thành điểm số để tự động hóa, nhưng việc định lượng đó là sáng tạo mới ngoài cổ thư, cần ghi rõ là diễn giải.

## 6. Kiểm chứng

- Unit test hiện kiểm thuật toán an sao và hạn bằng ca tính tay (37 ca). Chưa có kiểm chứng chéo với một phần mềm lập lá số độc lập hay bảng an sao in sẵn trên diện rộng (ví dụ quét toàn bộ 12 tháng × 12 giờ × 30 ngày × 5 cục đối chiếu bảng Tử Vi in sẵn). Hướng bổ sung: sinh bảng đối chiếu toàn diện và ghi kết quả vào `NOTES.md` của lần cập nhật sau.
- Demo dùng ba lá số tự tạo cùng năm Giáp Tý để dễ đối chiếu; chưa minh họa lá số thuộc can khác (đặc biệt can Canh có biến thể Tứ Hóa) và lá số Mệnh vô chính diệu. Hướng bổ sung: thêm lá số demo cho các trường hợp biên này.
