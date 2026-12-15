# KHOANG_TRONG — Giới hạn và chỗ chưa chắc của J0123

## Dữ kiện sinh

- Toàn bộ 24 người không có giờ sinh chắc chắn công khai trong nguồn đã dùng, nên chỉ lập ba trụ năm–tháng–ngày theo tiết khí. Không tách được nhóm có giờ/không giờ như đăng ký dự kiến; trụ giờ, đại vận chi tiết và đảng thế đầy đủ chưa vào rubric.
- Ngày sinh lấy từ Wikipedia; chưa đối chiếu giấy khai sinh hay nguồn sơ cấp. Người sinh thế kỷ 18–19 (P24 Babbage 1791, P01 Lovelace 1815) có rủi ro lịch và ghi chép cao hơn.

## Mẫu thiên lệch

- 17/24 người không cưới. H1 (cưới trong cửa sổ 8 năm) vì thế gần như không thể trúng ở đa số mẫu, và H2 trúng 3/24 toàn nhờ phủ định ở người không cưới. Đây là đặc điểm mẫu ít nổi tiếng gồm nhiều nhà khoa học/nghệ sĩ sống độc thân, không đại diện dân số chung.
- Mẫu chọn người đã mất có tiểu sử Wikipedia đủ dài; người ít nổi tiếng thật sự thường thiếu năm cưới/cha mẹ mất nên bị loại, tạo thiên lệch chọn mẫu ngược mục tiêu "ít nổi tiếng".
- 14 nữ, 10 nam; chưa đủ để tách tỷ lệ theo giới một cách có ý nghĩa.

## Tuổi sự kiện xấp xỉ

- Tuổi cưới/tan vỡ/cha mẹ mất tính theo năm (năm sự kiện trừ năm sinh), không theo ngày tháng. Sai số ±1 tuổi có thể lật ca sát mép cửa sổ như P17 cưới tuổi 26 so cửa sổ 28–35 (vẫn trượt) hay P24 cha mất tuổi 35 đúng mép dưới cửa sổ 35–49 (trúng). Không sửa hậu nghiệm.
- "Tan vỡ hôn nhân" gộp ly hôn và góa; hai cơ chế khác nhau nhưng rubric dùng một điểm tan vỡ. P10 góa tuổi 58, P12 ly hôn tuổi 30 đều chấm cùng mệnh đề H2.

## Chưa chắc cụ thể

- Mẹ của Lise Meitner (P07): năm mất chưa chắc trong nguồn đã dùng, L2 không chấm.
- Mẹ của Gregor Mendel (P23): năm mất chưa chắc, L2 không chấm. Vì vậy L2 chỉ 22 mệnh đề thay vì 24, tổng 94 thay vì 96.
- Một số năm cha/mẹ mất lấy từ trang nhân vật, chưa kiểm chéo trang cha/mẹ cho mọi ca.

## Rubric chưa đầy đủ so với Manh Phái

- Rubric chỉ quét lưu niên trên ba trụ: điểm tinh phối ngẫu, hợp/xung cung ngày, xung cung năm/tháng, can khắc tinh cha/mẹ. Chưa có đại vận, chưa xét đảng thế nguyên cục (bổ thần/tặc thần), tố công, hư thực, Tượng pháp nhiều lớp, cứu giải. Kết quả âm tính bác bỏ rubric rút gọn này, không bác bỏ mọi cách luận Manh Phái — nhưng cũng không cho phép khẳng định cách luận đầy đủ sẽ trúng nếu chưa đăng ký và kiểm riêng.
- Điểm lưu niên tuần hoàn nên gần như luôn có đỉnh ≥ ngưỡng; cơ chế phủ định "không cưới/không biến cố" yếu. H1 không có ca nào nhận định không cưới đúng hướng để cân bằng.
- Cửa sổ H1/H2 8 năm và L1/L2 15 năm là lựa chọn đăng ký trước, không tối ưu; đổi độ rộng hậu nghiệm sẽ là chọn kết quả.

## Mức mù

- Người lập biết một số tiểu sử nổi tiếng (Turing, Tesla, Kafka...). Giảm thiên lệch bằng đăng ký trước commit 61a8e98728cb57b3366fc800706fc995757c8b22, nhận định commit f8cce15180657ec531cc7eab2e332b7f1fcbef75 trước đối chiếu, rubric cơ học cố định. Không mù hoàn toàn; mẫu "ít nổi tiếng" chỉ giảm chứ không xóa vấn đề.
- Thứ tự chọn mẫu không ngẫu nhiên từ một khung dân số định trước; nền chéo và hoán vị kiểm trong mẫu, không sửa thiên lệch chọn mẫu.

## Việc cần làm nếu kiểm lại

1. Mẫu có giờ sinh chắc và tỷ lệ cưới gần dân số đích, đăng ký khung chọn mẫu trước.
2. Tách mệnh đề "có cưới" khỏi "cưới khi nào"; tách ly hôn khỏi góa.
3. Đưa đại vận và đảng thế nguyên cục vào rubric bằng quy tắc cơ học viết trước, không luận tay từng ca.
4. Tuổi sự kiện theo ngày tháng khi nguồn cho phép; ghi rõ ca sát mép.
5. Lặp lại hoán vị và nền chéo với cùng seed hoặc seed đăng ký mới.
