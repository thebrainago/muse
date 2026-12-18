# TONG_HOP — Hệ thống hóa quy tắc Manh Phái & Tử Bình cổ điển (J0169)

## Việc đã làm

Hệ thống hóa giáo lý Manh Phái (盲派) và nền Tử Bình (子平) cổ điển
thành bộ quy tắc chuẩn hóa, đọc được bằng máy, chỉ từ cổ thư thuộc
phạm vi công cộng (Uyên Hải Tử Bình, Tam Mệnh Thông Hội, Trích Thiên
Tủy, Tử Bình Chân Thuyên) và khẩu quyết Manh Phái truyền miệng ở dạng
diễn giải. Không trích nguyên văn; mọi luật là diễn giải tiếng Việt tự
viết, ghi rõ nền cổ thư và điều kiện phá.

## Kết quả theo số thật (do code đếm)

- **72 luật** `MP001`–`MP072`, đúng **12 luật mỗi nhóm** trong 6 nhóm:
  Thể–Dụng, Tác Công, Khố/Mộ, Chế/Hóa, Hình/Xung/Hợp/Xuyên, Ứng Kỳ.
  Vượt mục tiêu ≥ 60 luật và ≥ 6 luật/nhóm của đề.
- Mỗi luật đủ 11 trường theo schema đề bài (id, nhóm, tên, phát biểu,
  điều kiện, kết luận, điều kiện phá, nguồn, độ tin cậy nguồn, kiểm
  định được bằng code, giả mã); `build_rules.py` kiểm tra schema, id
  duy nhất, nhóm hợp lệ và xuất thống kê.
- **67/72 luật** có `kiem_dinh_duoc_bang_code = true` và giả mã chạy
  thật được; **5 luật** còn lại (MP012 vượng suy/tòng, MP037 nguyên lý
  chế hóa, MP046 chế quá độ, MP060 tham hợp vong xung, MP072 nguyên
  tắc ứng kỳ) cần phán đoán định tính nên ghi `false` kèm giả mã mô tả.
- `do_tin_cay_nguon = dien_giai` cho **72/72 luật**; không luật nào
  nhận là đã đối chiếu nguyên văn (xem `NGUON.md`).
- `code/bazi_relations.py`: đủ bảng can chi, âm dương, ngũ hành sinh
  khắc, tàng can, Lộc/Nhận, ngũ hợp can + hành hóa ứng viên, xung can,
  lục hợp, lục xung, lục hại = lục xuyên, tam hợp, bán hợp, tam hội,
  tam hình, Tý–Mão hình, tự hình, khố/mộ bốn hành, thập thần theo nhật
  chủ, phân loại Thể/Dụng.
- `code/test_bazi_relations.py`: **18/18 unit test đạt**, gồm các ca
  kinh điển đề bài yêu cầu (Tý–Ngọ xung, Tý–Sửu hợp, Dần–Tỵ–Thân tam
  hình, Giáp–Kỷ hợp) và kiểm tra mọi cặp can đều ra đúng thập thần.
- `code/apply_rules_demo.py`: áp 67 luật code được lên **4 tứ trụ minh
  họa tự tạo** (không phải người thật, đại vận/lưu niên giả định):
  kích hoạt lần lượt **31, 29, 28, 22** luật, tổng **110 lượt**, 0 lỗi
  chạy giả mã. Chi tiết ở `DEMO_AP_DUNG.md`.

## Nội dung đã hệ thống hóa theo đề

1. **Thể–Dụng:** Thể = nhật chủ, tỷ kiếp, ấn, Lộc/Nhận; Dụng = tài,
   quan sát, thực thương; khách vị năm/tháng đối chủ vị ngày/giờ;
   thông căn; proxy Thể vượng vô Dụng và giới hạn của proxy (MP001–MP012).
2. **Tác Công:** chế (quan chế tỷ kiếp, thực chế sát, tỷ kiếp chế tài,
   ấn chế thực, tài chế ấn), hợp lấy tài, hợp giữ quan, xung/hình/xuyên
   chế, thực thương sinh tài, phá công do hợp trói (MP013–MP024).
3. **Khố/Mộ:** Thìn thủy khố, Tuất hỏa khố, Sửu kim khố, Mùi mộc khố;
   tài khố, quan khố, khai khố bằng xung, khố đóng (proxy), hợp khố,
   nhật chủ/thực thương/tài nhập mộ, hình khai khố (MP025–MP036).
4. **Chế/Hóa:** có chế mới có hóa, thông quan, quan ấn/sát ấn tương
   sinh, chế sát thành hóa, tài sinh quan, ấn quá vượng, hợp hóa cần
   nguyệt lệnh, hợp không hóa là hợp trói, chế/sinh quá độ, cân bằng
   chế hóa (MP037–MP048).
5. **Hình/Xung/Hợp/Xuyên:** ngũ hợp can, xung can, lục hợp, tam hợp,
   bán hợp, tam hội, lục xung, hai bộ tam hình + Tý–Mão, tự hình, lục
   hại/xuyên, tham hợp vong xung (MP049–MP060), kèm bảng máy trong
   `bazi_relations.py`.
6. **Ứng Kỳ:** lưu niên xung/hợp/hình/xuyên chi ngày, xung khai khố,
   điền thực tam hợp, Dụng lộ can, đại vận chạm chữ làm công, nhập/khai
   mộ, tuế vận cùng xung, can lưu niên hợp nhật chủ, hợp trói/xung phá
   chữ làm công, nguyên tắc chạm chữ làm công (MP061–MP072).
7. **Đối chiếu hai hệ:** `SO_SANH_MANH_PHAI_TU_BINH.md`.

## Kết luận

- Phần cơ chế của Manh Phái (vị trí khách/chủ, quan hệ xung/hợp/hình/
  xuyên, khố đóng/mở, vận niên chạm chữ) chuẩn hóa thành điều kiện máy
  được gần như toàn bộ; phần còn kháng mã hóa là phán đoán lực: vượng
  suy tổng thể, mức chế đủ/thừa, lực hợp so với xung. Năm luật `false`
  nằm đúng ở vùng này, và các luật proxy đếm (MP011, MP032, MP043,
  MP047) đã ghi rõ là proxy sàng lọc, không thay phán đoán theo lệnh.
- Bộ luật này là **hệ thống hóa giáo lý**, không phải bằng chứng giáo
  lý đúng. Demo tứ trụ tự tạo chỉ chứng minh điều kiện chạy được.

## Hướng kiểm định tiếp theo

1. Đối chiếu nguyên văn từng nhóm luật với bản công khai đã liệt kê ở
   `NGUON.md` (kể cả bổ sung bản Tử Bình Chân Thuyên), nâng dần
   `do_tin_cay_nguon` từ `dien_giai` lên `da_doi_chieu` kèm thiên/mục
   và URL cụ thể; trích nguyên văn nếu cần phải ≤ 100 chữ/đoạn.
2. Mã hóa thuật toán vượng suy minh bạch (lệnh tháng, thông căn, trọng
   số vị trí) để 5 luật định tính thành kiểm định được, và thay các
   proxy đếm bằng điểm lực có trọng số đã đăng ký trước.
3. Kiểm định thực nghiệm kiểu đăng ký trước: chọn trước một tập luật
   (ví dụ luật khố và ứng kỳ), định nghĩa nhãn kết cục khách quan, thu
   ca công khai có giờ sinh tin cậy kèm URL nguồn, so với tỷ lệ nền và
   kiểm soát đa so sánh; không sửa luật sau khi xem kết cục.
4. Ghi dị bản khẩu quyết (khách/chủ, Nhận can âm, hành hóa Ngọ–Mùi)
   thành biến thể luật riêng thay vì trộn vào một phát biểu.
