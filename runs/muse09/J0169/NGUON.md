# NGUON — Nguồn và mức đối chiếu (J0169)

## Nguyên tắc đã áp dụng

- Chỉ dùng cổ thư thuộc phạm vi công cộng nêu trong đề và khẩu quyết
  Manh Phái truyền miệng ở dạng diễn giải. Không dùng sách, giáo trình
  hay tài liệu thương mại hiện đại còn bản quyền; không dùng
  LibGen/Anna's Archive hay kho chia sẻ.
- **Không có trích dẫn nguyên văn nào** trong toàn bộ đầu ra. Mọi phát
  biểu luật đều là diễn giải tiếng Việt tự viết từ giáo lý cổ điển.
  Vì vậy trường `do_tin_cay_nguon` của cả 72/72 luật là `dien_giai`,
  không luật nào ghi `da_doi_chieu`.
- Việc tra cứu mạng trong phiên này chỉ dùng để xác nhận bản công khai
  của từng cổ thư tồn tại ở đâu và tên một số thiên/mục (đặc biệt mục
  lục quyển 2 của Tam Mệnh Thông Hội: luận thập can hợp, luận chi
  nguyên lục hợp, luận chi nguyên tam hợp, luận lục hại, luận tam
  hình, luận xung kích, luận đại vận). Tên thiên/mục ghi trong trường
  `nguon` của từng luật là "nền cổ thư" cho diễn giải, **không** phải
  khẳng định đã đối chiếu từng câu với bản văn.

## Bản công khai đã xác nhận (tra cứu 2026-12-18)

| Cổ thư | Bản công khai | Ghi chú |
|---|---|---|
| Uyên Hải Tử Bình 《淵海子平》 | https://zh.wikisource.org/wiki/%E6%B7%B5%E6%B5%B7%E5%AD%90%E5%B9%B3 | Wikisource tiếng Trung; trang này tự ghi nguồn bản chưa rõ, dùng thận trọng |
| Tam Mệnh Thông Hội 《三命通會》 | https://ctext.org/wiki.pl?if=gb&res=532360 | ctext.org, bản Tứ Khố Toàn Thư; mục lục quyển 2 dùng để xác nhận tên mục |
| Tam Mệnh Thông Hội, quyển 2 | https://zh.wikisource.org/zh-hant/%E4%B8%89%E5%91%BD%E9%80%9A%E6%9C%83/%E5%8D%B7%E4%BA%8C | Wikisource tiếng Trung |
| Trích Thiên Tủy 《滴天髓》 (bản Xiển Vi) | https://zh.wikisource.org/zh-hant/%E6%BB%B4%E5%A4%A9%E9%AB%93%E9%97%A1%E5%BE%AE | Wikisource tiếng Trung; gồm nguyên chú và Nhậm Thiết Tiều chú, khi đối chiếu cần tách lớp văn bản |
| Tử Bình Chân Thuyên 《子平真詮》 | (chưa tìm thấy bản Wikisource/ctext trong lần tra cứu này) | Luật nền sách này đều ghi diễn giải kiến thức chung; cần bổ sung URL bản công khai khi đối chiếu nguyên văn |
| Khẩu quyết Manh Phái | truyền miệng, phạm vi công cộng | Chỉ ghi dạng diễn giải (khách–chủ, thể–dụng, tác công, khố); không chép từ sách hiện đại |

## Phân loại câu chữ trong đầu ra

- Câu lấy từ bản văn đã tra được: **không có** (không trích nguyên văn).
- Câu diễn giải từ kiến thức chung về giáo lý cổ điển: **toàn bộ**
  phát biểu luật, bảng quan hệ can chi, và các file tổng hợp.
- Số liệu (72 luật, 12 luật/nhóm, 67 luật kiểm định được bằng code,
  18 unit test, số luật kích hoạt trong demo) đều do code đếm/tính ra
  từ file kết quả, không phải số liệu mệnh lý.
