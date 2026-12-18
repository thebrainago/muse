# NOTES — J0171

## Cách làm

1. Tra bản văn cổ thư công cộng: mục lục 《紫微斗數全書》 trên Wikisource tiếng Trung để xác nhận cấu trúc ba quyển và danh mục thiên/mục; bản văn quyển một (Thái Vi Phú, Hình Tính Phú, Tinh Viên Luận, Đẩu Số Chuẩn Thằng, Đẩu Số Phát Vi Luận, Cốt Tủy Phú, Nữ Mệnh Cốt Tủy Phú, các thiên đắc địa/thất hãm và Định Phú/Quý/Bần Tiện/Tạp Cục) để lấy trích dẫn ngắn và nội dung cách cục; khẩu quyết Tứ Hóa 〈安祿權科忌四星變化訣〉 qua trang tra cứu trích cổ thư. Chi tiết ở `NGUON.md`.
2. Viết `code/tuvi_core.py` cài thuật toán an sao cổ điển, kiểm bằng `code/test_tuvi_core.py` (37 ca tự tính tay, đạt 37/37 sau khi sửa một lỗi ngũ hổ độn ở cung Tý/Sửu và một ca tính tay sai trong test).
3. Viết `code/build_rules.py` chứa 98 luật viết tay theo bảy nhóm, sinh `rules.json` và `BANG_TU_HOA.csv`, kiểm schema và thống kê. Trong quá trình viết, một số luật thiếu trường `linh_vuc` đã được bổ sung bằng script theo từ khóa tên luật và kiểm lại schema.
4. Chọn ba lá số demo bằng cách quét tự động tìm ngày giờ tự tạo trúng các cách tiêu biểu (Tử Phủ đồng cung, Cơ Nguyệt Đồng Lương, Sát Phá Tham + Hỏa Tham), rồi chạy `code/apply_rules_demo.py` sinh `DEMO_AP_DUNG.md`.
5. Sinh `RULEBOOK.md` từ dữ liệu trong `tuvi_core.py` và `rules.json` để số liệu khớp nhau; viết tay `NGUON.md`, `TONG_HOP.md`, `KHOANG_TRONG.md`, `NOTES.md`; sinh `SUMMARY.md` từ thống kê của `build_rules.py`.
6. Bản đóng gói đầu tiên lưu tại `/work/out/J0171.zip` đã mất khi máy ảo được thay thế; toàn bộ bộ file được dựng lại nguyên trạng trong thư mục làm việc bền vững, chạy lại toàn bộ kiểm tra (37/37 test, schema đạt, demo 33/30/30 luật trúng), rồi đóng gói lại và đính kèm trong chat theo yêu cầu của người dùng.

## Quyết định kỹ thuật đáng ghi

- **Bảng Tứ Hóa mặc định**: theo Toàn Thư (khẩu quyết quyển hai). Biến thể can Mậu/Canh/Nhâm ghi chú riêng, không trộn vào bảng mặc định.
- **Miếu hãm**: rút gọn ba mức (miếu/vượng/hãm) cho code; ghi rõ là rút gọn trong `RULEBOOK.md` và `KHOANG_TRONG.md`.
- **Linh Tinh**: đếm nghịch tới giờ sinh; trường phái đếm thuận ghi ở `KHOANG_TRONG.md`.
- **Luật nhóm `han` trong demo**: không chấm trúng/không trên lá số tĩnh vì phụ thuộc tuổi và năm lưu niên; minh họa riêng bằng đại hạn/tiểu hạn/lưu niên ở tuổi mụ 35, năm lưu niên tự tạo Bính Dần.
- **Luật nhóm `cung` và luật phương pháp tam phương**: trong demo luôn tính là áp dụng được (chúng là khung tra cứu từng cung), vì vậy số luật trúng của mỗi lá số gồm cả 12 luật cung và các luật phương pháp; bảng demo ghi rõ điều kiện phá để người đọc tự đánh giá cát sát thực tế của từng cung.
- **MANIFEST.json**: liệt kê mọi file kết quả trừ chính `MANIFEST.json` (file không thể chứa sha256 của chính nó); trường `outputs` gồm `path`, `bytes`, `sha256` tính sau khi mọi file khác đã chốt.

## Kết quả kiểm tra

- `code/test_tuvi_core.py`: 37/37 ca đạt.
- `code/build_rules.py`: schema đạt; 98 luật; theo nhóm: chinh_tinh 22, phu_tinh 16, tu_hoa 14, tam_phuong 8, cach_cuc 16, cung 12, han 10; kiểm định được bằng code 90/98; đã đối chiếu bản văn 94/98, diễn giải 4/98.
- `code/apply_rules_demo.py`: lá số A trúng 33 luật, lá số B trúng 30 luật, lá số C trúng 30 luật (trên 90 luật kiểm định được bằng code, trong đó 8 luật hạn không chấm trên lá số tĩnh).

## Trạng thái

Hoàn thành toàn bộ đầu ra yêu cầu; không có phần nào phải dừng giữa chừng. Khoảng trống còn lại là giới hạn độ sâu/nguồn, ghi ở `KHOANG_TRONG.md`, không ảnh hưởng tính hoàn chỉnh của bộ file nộp.
