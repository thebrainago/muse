# TY_LE — J0121 tỷ lệ nền, hoán vị và độ nhạy

## Kết luận thẳng

**KHÔNG vượt tỷ lệ nền.** Tỷ lệ trúng ứng kỳ quan sát 12/89 = 13,5%
thấp hơn nền chéo 341/2047 = 16,7%, thấp hơn trung bình hoán vị
16,5%, và thấp hơn nhiều so với phân vị 95 của hoán vị là 21,3%.
p hoán vị một phía bằng 0,897. Theo tiêu chí đăng ký trước, chỉ vượt
nền khi tỷ lệ trúng cao hơn nền chéo và p nhỏ hơn 0,05; J0121 không
đạt điều kiện nào, nên kết luận là không vượt nền, không phải chưa rõ.

## Mẫu số và cách đếm

- 24 người, mỗi người 4 mệnh đề ứng kỳ V1–V4, tổng danh nghĩa 96 ô.
- V1 có 7 ô NA vì 7 người không cưới; các ô này loại khỏi mẫu số,
  còn 89 ô chấm được. NA không tính trúng và không tính trượt.
- Trúng: V1 5/17, V2 2/24, V3 3/24, V4 2/24; gộp 12/89 = 13,5%.
- F1 thọ trên 70 trúng 10/24; F2 hôn nhân bền trúng 16/24. Hai câu
  cố định này báo cáo riêng, không cộng vào tỷ lệ ứng kỳ chính.
- Nhận định đóng băng ở commit `4381fd48c0a02b392c9c7e16c00b771a4fb9b721`,
  SHA-256 `76f75d895893cbd0c11b8e9a3e654f44fec6ed867da41cc49debabfe55b60e33`;
  đăng ký ở commit `76b5ee726aca10d64fa917c295c1e02b9eb6ffae`.

## Nền cửa sổ lý thuyết theo mệnh đề

Nền lý thuyết giả định tuổi sự kiện phân bố đều trên khoảng tuổi khả
thi đã đăng ký; đây là nền thô để đọc từng mệnh đề, không phải nền
chính của tiêu chí kết luận.

| Mệnh đề | Cửa sổ | Khoảng khả thi | Nền lý thuyết | Quan sát | Chênh |
|---|---:|---:|---:|---:|---:|
| V1 cưới | 5 năm | 18–45, dài 28 | 17,9% | 29,4% | +11,5 điểm |
| V2 biến cố | 5 năm | sau 20, dài 50 | 10,0% | 8,3% | −1,7 điểm |
| V3 đỉnh nghề | 5 năm | 25–60, dài 36 | 13,9% | 12,5% | −1,4 điểm |
| V4 tuổi mất | 10 năm | sau 50, dài 41 | 24,4% | 8,3% | −16,1 điểm |

- Kỳ vọng trúng theo nền lý thuyết: 17 nhân 5/28 cộng 24 nhân 5/50
  cộng 24 nhân 5/36 cộng 24 nhân 10/41, xấp xỉ 14,6 ô trên 89,
  tức khoảng 16,4%, gần nền chéo 16,7% đo trực tiếp trên mẫu.
- Quan sát 12 ô thấp hơn kỳ vọng nền khoảng 2,6 ô. Chênh lệch không
  lớn theo số ô tuyệt đối, nhưng chiều lệch ngược kỳ vọng và hoán vị
  cho thấy mức này hoàn toàn thường gặp khi xáo trộn ngẫu nhiên.
- V1 là mệnh đề duy nhất trên nền riêng; V4 dưới nền riêng sâu nhất
  vì cửa sổ 10 năm rộng mà tuổi mất thật phân tán cả trước 50 và
  sau cửa sổ maraka đầu tiên.

## Nền chéo, nền chính của đề

- Nền chéo chấm cửa sổ của người này trên tuổi sự kiện của người khác,
  giữ nguyên độ dài cửa sổ, phân bố tuổi sự kiện của mẫu và số NA.
- Kết quả nền chéo: 341/2047 = 16,7%. Mẫu số 2047 là số cặp cửa sổ
  và tuổi sự kiện chấm được khi ghép chéo trong mẫu.
- Nền chéo tốt hơn nền đều lý thuyết vì nó hấp thụ hình dạng thật của
  phân bố tuổi cưới, biến cố, đỉnh nghề và tuổi mất trong mẫu này.
- Quan sát 13,5% thấp hơn nền chéo 3,2 điểm phần trăm. Nếu cửa sổ
  dasha mang thông tin định thời thật, tỷ lệ thật phải nằm trên mức
  ghép chéo này; nó nằm dưới.

## Phép hoán vị lá số và tiểu sử

- Hoán vị toàn bộ hồ sơ cửa sổ giữa 24 người, giữ nguyên tuổi sự kiện
  và cấu trúc NA, chấm lại 89 ô, lặp 10000 lần, seed cố định 20261216.
- Trung bình hoán vị 16,5%, phân vị 95 là 21,3%, quan sát 13,5%.
- p một phía bằng (số lần hoán vị trúng bằng hoặc hơn quan sát cộng 1)
  chia 10001, bằng 0,897.
- Đọc p đúng cách: nếu cửa sổ không liên quan tới tiểu sử, khoảng
  89,7% lần xáo trộn vẫn cho kết quả bằng hoặc tốt hơn kết quả thật.
  Đây không phải xác suất lý thuyết sai, mà là vị trí của quan sát
  trong phân bố không tín hiệu.
- Muốn đạt p nhỏ hơn 0,05 trên thiết kế này, tỷ lệ trúng cần vượt
  phân vị 95, tức trên 21,3%, tương đương ít nhất 19/89 ô trúng.
  Quan sát thiếu 7 ô so với ngưỡng đó; không phải trượt sát nút.

## Nền cho F1 và F2

| Câu | Trúng | Tỷ lệ yes trong mẫu | Nền đa số | Nền 50% | Kết luận |
|---|---:|---:|---:|---:|---|
| F1 thọ trên 70 | 10/24 = 41,7% | 9/24 = 37,5% | 62,5% | 50% | dưới cả hai nền |
| F2 hôn nhân bền | 16/24 = 66,7% | 8/24 = 33,3% | 66,7% | 50% | bằng nền đa số |

- F2 cao hơn nền đồng xu 50% chỉ vì lớp đa số trong mẫu là không bền;
  đoán toàn 0 đạt đúng 16/24 như quy tắc. So với nền đồng xu mà bỏ
  nền đa số là cách đọc sai đã cảnh báo từ J0111.
- F1 thua cả nền đồng xu lẫn nền đa số, cùng chiều với Q2 thọ của
  J0111 là câu duy nhất từng trên nền riêng nhưng không cứu được gộp.
- F1/F2 không đổi kết luận ứng kỳ; chúng cho thấy câu cố định rút
  gọn cũng không phân biệt được trên mẫu ít nổi tiếng này.

## Độ nhạy và các cách đọc phải tránh

- Đổi một ô trúng thành trượt hoặc ngược lại đổi tỷ lệ gộp khoảng
  1,1 điểm phần trăm; cần thêm 3 ô mới chạm nền chéo 16,7% và thêm
  7 ô mới vượt phân vị 95 của hoán vị. Kết luận không treo trên một ca.
- Loại V4 hậu nghiệm sẽ cho 10/65 = 15,4%, vẫn dưới nền chéo tương
  ứng của ba mệnh đề còn lại và vi phạm tiêu chí gộp đã đăng ký;
  không dùng cách loại này làm kết luận.
- Chỉ lấy V1 cho 29,4% là chọn mệnh đề tốt nhất sau đối chiếu; với
  bốn mệnh đề, một mệnh đề trên nền riêng là điều thường gặp ngẫu nhiên.
- Mở rộng cửa sổ sau khi thấy tuổi sự kiện, đổi mốc V2/V3, hoặc đổi
  chủ nhà theo Lagna khác đều là sửa nhận định sau đối chiếu; các
  phân tích như vậy chỉ được ghi hậu nghiệm và phải đăng ký lại ở đề sau.
- Giờ sinh yếu và Lagna biên cung là nguồn nhiễu thật, nhưng nhiễu
  giờ không giải thích được p bằng 0,897 theo hướng có lợi: nếu giờ
  đúng hơn làm cửa sổ đúng hơn, đó là giả thuyết mới cần mẫu và đăng
  ký mới, không phải kết quả của đề này.
- Mẫu 24 người cho lực thống kê hạn chế với hiệu ứng nhỏ; đề này loại
  trừ được hiệu ứng lớn theo thiết kế cửa sổ hiện tại, không loại trừ
  mọi hiệu ứng rất nhỏ. Câu kết luận đúng phạm vi là không vượt nền
  trên mẫu và quy tắc đã đăng ký.

## So với J0111 và J0109

- J0111: 23 nhân vật nổi tiếng, năm câu nhị phân, đúng 53/114 =
  46,5%, nền đa số khoảng 57,9%, hoán vị p = 0,695. Không vượt nền.
- J0109: 24 ca, 120 nhận định nhị phân, trúng 49,2%, nền 71,7%,
  hoán vị 52,8%. Không vượt nền.
- J0121: 24 người ít nổi tiếng, cửa sổ ứng kỳ dasha đăng ký trước,
  trúng 12/89 = 13,5%, nền chéo 16,7%, hoán vị p = 0,897.
  Không vượt nền, và là p cao nhất trong ba đề, tức quan sát nằm
  sâu nhất trong vùng thường gặp của phân bố xáo trộn.
- Ba đề khác mẫu, khác dạng mệnh đề, khác nền, cùng kết luận. Điểm
  chung là quy tắc cơ học rút gọn theo đảng thế chủ nhà/karaka chưa
  cho tín hiệu đo được; điểm khác là J0121 đã khóa quy tắc và nhận
  định bằng commit trước đối chiếu nên khó đổ cho chọn hậu nghiệm.
- Không cộng gộp ba tỷ lệ thành một tỷ lệ chung vì nền và mẫu số
  khác nhau; so sánh đúng là so vị trí so với nền của từng đề.

## Thiết kế cần có nếu muốn kiểm lại

- Đăng ký trước mẫu lớn hơn, giờ sinh có giấy tờ gốc, mốc sự kiện do
  người chấm độc lập chọn theo rubric viết trước, và một mệnh đề chính
  duy nhất thay vì bốn mệnh đề gộp.
- Khóa ayanamsa, hệ dasha, cách xử lý NA, cửa sổ và tiêu chí vượt nền
  bằng commit như đề này đã làm; giữ seed hoán vị cố định.
- Báo cáo nền chéo, nền đa số cho câu nhị phân, phân vị hoán vị và
  số ô thiếu để chạm ngưỡng, như file này, để người đọc thấy khoảng
  cách tới ý nghĩa thay vì chỉ thấy một tỷ lệ phần trăm.
- Nếu luận đầy đủ theo Tượng pháp và đảng thế được cho là mạnh hơn
  quy tắc cơ học, cách luận đó phải được viết thành quy trình chấm
  được trước khi mở tiểu sử; luận tự do sau khi biết kết quả không
  tạo ra tỷ lệ so được với nền.

## Câu trích dẫn chuẩn

J0121 đăng ký trước bốn cửa sổ ứng kỳ dasha trên 24 người ít nổi
tiếng: trúng 12/89 = 13,5%, nền chéo 341/2047 = 16,7%, hoán vị
10000 lần seed 20261216 cho trung bình 16,5%, phân vị 95 là 21,3%,
p = 0,897. Kết luận: không vượt tỷ lệ nền.

## Ghi chú tái lập

- Đầu vào chấm: NHAN_DINH_TRUOC.csv đóng băng và SU_KIEN.csv tuổi sự kiện.
- Mọi tỷ lệ trong file này tính lại được từ hai file trên và số nền,
  hoán vị đã ghi; seed 20261216 cố định cho phép chạy lại cùng kết quả.
- Không file nào trong hai file chấm sửa nhận định gốc sau đối chiếu.
