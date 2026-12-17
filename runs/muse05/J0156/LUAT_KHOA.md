# J0156 — Luật khóa (nguyên văn như DANG_KY_TRUOC.md mục 4)

Khóa trước khi ghép nhãn test. Định nghĩa code: `code/laws.py`. TV04/TV09 không đăng ký (không có nhãn lanh_dao).

| Mã | Định nghĩa code (bắn khi) | Bài toán | Hướng |
|---|---|---|---|
| TV01 | Mệnh có Thất Sát/Phá Quân/Tham Lang (Sát Phá Tham thủ Mệnh) | giau_lon | bắn → 1 |
| TV02 | Mệnh có Thiên Cơ/Thái Âm/Thiên Đồng/Thiên Lương (Cơ Nguyệt Đồng Lương thủ Mệnh) | giau_lon | bắn → 0 |
| TV03 | Hóa Lộc tại Tài Bạch hoặc Lộc Tồn tại Tài Bạch | giau_lon | bắn → 1 |
| TV05 | Hóa Kỵ tại Phu Thê hoặc sát tinh Kình/Đà/Hỏa/Linh/Không/Kiếp tại Phu Thê | hon_nhan | bắn → 0 |
| TV06 | Phu Thê có Tả Phù/Hữu Bật/Thiên Khôi/Thiên Việt hoặc Hóa Lộc, và không sát | hon_nhan | bắn → 1 |
| TV07 | Mệnh có Thiên Lương/Thiên Đồng/Thái Âm và Phúc Đức không có Hỏa/Linh/Không/Kiếp | tho | bắn → 1 |
| TV08 | Mệnh Vô Chính Diệu | tho | bắn → 0 |
| TV10 | Hóa Kỵ tại Thiên Di (đối xung Mệnh) hoặc ≥2 sát tinh tại Mệnh | tho | bắn → 0 |
