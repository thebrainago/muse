# J0173 — Ghi chú quá trình

- Job hoàn thành toàn bộ trong hộp cát bằng Python; không cần mạng, không tải tài liệu, không dùng nguồn thương mại hay kho lưu trữ chia sẻ.
- Môi trường có sẵn Python 3.12 và `jsonschema` 4.10.3 nên không phải cài thêm thư viện.
- Trong lúc phát triển, một unit test bắt được lỗi thiết kế: cách gộp luật cũ (trung bình nhân 0,75) làm luật chính MP01 xung khai khố bị hai luật phụ ngược dấu kéo thành trung lập. Đã sửa thành cách gộp "luật mạnh nhất giữ nguyên, luật còn lại cộng 30%" và ghi mâu thuẫn nội bộ thay vì triệt tiêu lặng lẽ; sau sửa 31/31 test đạt.
- Alias trong MANIFEST ghi `muse10` đúng như mục cách nộp bài của đề J0173 yêu cầu, dù chuỗi job trước dùng alias muse06.
- MANIFEST.json liệt kê mọi file kết quả kèm bytes và sha256, trừ chính MANIFEST.json (không thể tự chứa hash của chính nó); file zip được tạo sau manifest nên không nằm trong danh sách.
- Kết quả lưu tại `/work/out/J0173/` và đóng gói `/work/out/J0173.zip` theo đề; đồng thời giữ bản sao trong workspace để đính kèm trong chat, hai bản được đối chiếu hash trước khi báo cáo.
- Không có dữ liệu sự kiện thật của nhân vật công khai trong môi trường nên phần đánh giá thật không thực hiện; demo hoàn toàn tự tạo và ghi rõ như vậy.
