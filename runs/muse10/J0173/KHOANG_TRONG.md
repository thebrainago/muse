# J0173 — Khoảng trống còn lại

## Khoảng trống của adapter tối thiểu

- **Manh Phái**: chưa lập trụ tháng/ngày/giờ, chưa xác định dụng thần, chưa xét đảng thế, tượng pháp, hợp/xung/hình/hại đầy đủ, chưa khởi đại vận theo tháng sinh và chiều thuận nghịch. Đại vận hiện là xấp xỉ thập niên tự viết. Can chi năm chưa xét ranh giới Lập Xuân nên sự kiện tháng 1-2 chưa chắc.
- **Tử Vi**: chưa có lịch âm, chưa an sao thật, chưa xét đại hạn/tiểu hạn, vòng Tràng Sinh, Tuần/Triệt. Cung Mệnh ước lượng từ tháng dương lịch là xấp xỉ chưa chắc; mọi giải thích của adapter đều ghi rõ điều này. Cần engine lập lá số thật thay vào cùng giao diện.
- **Human Design**: chưa tính bodygraph, type, authority, profile, cổng/kênh, transit thật theo ephemeris. Chỉ có cửa sổ tuổi chu kỳ cố định; mốc chu kỳ thật lệch theo ngày giờ sinh và vị trí thiên thể.

## Khoảng trống dữ liệu và hiệu chuẩn

- Chưa có tập sự kiện có nhãn (người thật, nguồn kiểm chứng được, chấm mù) nên trọng số vẫn là giả định thiết kế; cơ chế hồi quy logistic mới được kiểm trên dữ liệu tổng hợp tự tạo trong unit test.
- Chưa đo độ tin cậy giữa các hệ, chưa có đường cong hiệu chuẩn, chưa kiểm tra rò rỉ nhãn trên dữ liệu thật.
- Demo chỉ gồm dữ liệu tự tạo; không có dữ liệu sự kiện thật của nhân vật công khai trong môi trường nên phần đánh giá thật để trống có chủ đích, không bịa.

## Khoảng trống nguồn

- Chưa đối chiếu bản văn cổ trên thư viện số công cộng (Wikisource, ctext.org, archive.org public domain) cho từng luật; hiện mọi luật là diễn giải từ kiến thức chung và ví dụ trong đề, ghi rõ trong `NGUON.md`. Khi nâng cấp cần bổ sung vị trí nguồn cho từng luật và giữ giới hạn trích nguyên văn ≤ 100 chữ mỗi đoạn.
- Human Design là hệ hiện đại còn tài liệu thương mại; adapter cố ý chỉ dùng mốc chu kỳ cơ bản trong đề, nên độ phủ của hệ này mỏng nhất trong ba hệ.

## Khoảng trống phần mềm

- Chưa có giao diện đồ họa/API dịch vụ; chỉ có thư viện Python và CLI.
- Chưa xử lý múi giờ/lịch pháp khi quy đổi giờ sinh (trường `mui_gio` mới được lưu và kiểm định dạng, chưa dùng để quy đổi).
- Chưa có test hiệu năng, test dữ liệu lớn, hay kiểm tra tương thích ngược khi đổi phiên bản schema/trọng số.
- Bộ kiểm hợp lệ dự phòng khi thiếu `jsonschema` chỉ kiểm trường bắt buộc và khoảng số, không thay được kiểm enum/pattern đầy đủ.
