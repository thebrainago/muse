# KHOANG_TRONG — Khoảng trống và giới hạn (J0169)

Mục tiêu số lượng đã đạt (72 luật, 12 luật/nhóm), nên không có nhóm
nào dưới ngưỡng phải giải trình. Các khoảng trống còn lại là về độ sâu
đối chiếu và mức mã hóa:

1. **Chưa đối chiếu nguyên văn.** Cả 72 luật là diễn giải
   (`do_tin_cay_nguon = dien_giai`). Tra cứu mạng chỉ xác nhận bản công
   khai và tên thiên/mục (chủ yếu mục lục quyển 2 Tam Mệnh Thông Hội);
   chưa đọc đối chiếu từng câu. Riêng Tử Bình Chân Thuyên chưa tìm thấy
   bản Wikisource/ctext trong lần tra cứu này nên chưa có URL bản công
   khai cho sách đó (xem `NGUON.md`).
2. **Năm luật chưa kiểm định được bằng code** vì cần phán đoán lực định
   tính: MP012 (vượng suy, tòng cách), MP037 (có chế mới có hóa),
   MP046 (chế quá độ), MP060 (tham hợp vong xung), MP072 (nguyên tắc
   ứng kỳ chạm chữ làm công). Giả mã của chúng là mô tả, không chạy.
3. **Proxy đếm thay phán đoán lực** ở MP011, MP032, MP043, MP047 và
   điều kiện thông căn ở MP041: đếm số lần xuất hiện can + tàng can,
   bỏ qua trọng số lệnh tháng, vị trí và khoảng cách. Chỉ dùng sàng
   lọc; kết luận thật cần thuật toán vượng suy đăng ký trước.
4. **Điều kiện hợp hóa rút gọn.** MP044 chỉ xét nguyệt lệnh trợ hóa
   khí; chưa xét hóa khí thông căn đủ mạnh, can hợp bị xung/tranh hợp,
   và dị bản về hành hóa của lục hợp Ngọ–Mùi (bảng ghi `None`).
5. **Dị bản khẩu quyết chưa tách thành biến thể:** cách chia khách/chủ
   (một số phái chia khác năm-tháng/ngày-giờ), Nhận cho can âm (bảng
   ghi cả hai nhưng luật chưa phân biệt phái), lực bán hợp sinh địa so
   với mộ địa, khai khố bằng hình so với xung.
6. **Chưa hệ thống hóa:** cách cục đặc biệt và tòng cách chi tiết, điều
   hậu, thần sát, nạp âm, thai nguyên/mệnh cung, thuật toán khởi đại
   vận và đổi giờ sinh thành tứ trụ (demo nhận tứ trụ cho sẵn).
7. **Chưa kiểm định thực nghiệm.** Demo dùng 4 tứ trụ tự tạo và vận
   niên giả định; số luật kích hoạt (31/29/28/22) chỉ chứng minh điều
   kiện máy chạy được, không phải bằng chứng luật đúng trên người thật.
8. **Ứng kỳ chưa có thang thời gian:** luật ứng kỳ xét quan hệ của một
   đại vận/lưu niên cho sẵn, chưa sinh chuỗi vận niên từ năm sinh và
   chưa xét lưu nguyệt/lưu nhật.
