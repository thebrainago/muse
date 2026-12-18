# J0173 — Nguồn và ranh giới diễn giải

## Tuyên bố nguồn

- Job này **không tra cứu và không trích nguyên văn** bất kỳ cổ thư nào. Toàn bộ luật trong ba adapter là **diễn giải tự viết từ kiến thức chung** về giáo lý cổ điển thuộc phạm vi công cộng (can chi, lục hợp, xung, ngũ hành sinh/khắc, Tứ Hóa, cung chủ đề Tử Vi) và các mốc chu kỳ Human Design cơ bản nêu ngay trong đề J0173, cộng chu kỳ thiên văn thông dụng của Mộc Tinh/Khải Long/Thổ Tinh.
- Không dùng sách, giáo trình hay tài liệu thương mại hiện đại còn bản quyền; không tải tài liệu từ kho lưu trữ chia sẻ; không dùng LibGen/Anna's Archive.
- Vì không đối chiếu bản văn, tài liệu này không ghi URL trích dẫn cho từng luật và không gán luật nào cho một cổ thư cụ thể. Khi nâng cấp adapter bằng engine thật, cần bổ sung đối chiếu bản văn công khai (ví dụ Wikisource tiếng Trung, ctext.org, archive.org mục public domain) và ghi vị trí nguồn cho từng luật tại đây.

## Phân biệt nguồn và suy diễn

| Nội dung | Trạng thái |
|---|---|
| Chu kỳ can chi 60 năm, lục hợp, xung, sinh/khắc ngũ hành, bảng Tứ Hóa theo can, thứ tự 12 cung Tử Vi | Kiến thức cổ điển phổ biến, diễn giải lại bằng lời người viết |
| Xung khai khố tài cho tài lộc; Thổ Tinh phản hồi khoảng 29 tuổi; Thiên Vương tinh đối khoảng 40-42 tuổi | Ví dụ nêu trong đề J0173 |
| Valence từng luật theo loại sự kiện, cách gộp luật (luật mạnh nhất + 30% luật còn lại), đại vận xấp xỉ theo thập niên, cung Mệnh ước lượng từ tháng dương lịch, trọng số, thưởng/phạt, ngưỡng phân xử | **Giả định thiết kế tự viết của J0173**, chưa hiệu chuẩn, không phải giáo lý cổ điển |
| Dữ liệu trong `examples/` và `DEMO_KET_QUA.json` | Minh họa tự tạo, không phải người thật hay sự kiện thật |
| Mọi con số trong báo cáo | Do code tính ra hoặc đếm từ file kết quả (31 unit test, 8 sự kiện demo, 17 luật) |

## Điều chưa chắc

- Cung Tử Vi ước lượng từ tháng dương lịch thay lịch âm: chưa chắc, chỉ là chỗ giữ giao diện cho engine thật.
- Can chi năm theo năm dương lịch chưa xét ranh giới Lập Xuân/Tết: sự kiện tháng 1-2 chưa chắc.
- Human Design là hệ hiện đại; adapter chỉ dùng mốc chu kỳ cơ bản trong đề, không tái tạo hệ thống thương mại của nó.
