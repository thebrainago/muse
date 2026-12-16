# J0140 — THUAT_TOAN_U2 (thuật toán luận duy nhất cho cửa sổ U2)

File này ghi thuật toán chọn cửa sổ U2 thành một thủ tục xác định chạy được từ lá số, không cần người luận. Mã cài đặt ở `code/u2_algo.py`. Thuật toán biến quy tắc 6/7 của J0009 (QUY_TRINH_LUAN bước 4 đảng thế và bước 13 đại vận) và quy tắc chọn cửa sổ đã đóng băng ở J0117/J0132 thành bảng điểm cố định. Nó không đổi quy tắc U2 và không đổi tiêu chí chính của phép kiểm chứng khẳng định (cửa sổ trung vị ba nhóm); nó là cửa sổ phụ để trả lời câu hỏi quy trình đơn lẻ có thay được đồng thuận ba nhóm không.

## Đầu vào và đầu ra

Đầu vào: trụ năm/tháng/ngày và trụ giờ nếu có giờ sinh mức (a)/(b), giới tính để lập dãy đại vận, và dãy đại vận kèm khoảng tuổi. Tuổi = năm sự kiện − năm sinh; cửa sổ là khoảng tuổi đóng [đầu, cuối] với cuối − đầu ≤ 9. Vận xét là mọi đại vận có tuổi đầu < 75, hiểu theo cách các nhóm luận J0132 đã làm (cửa sổ được phép kéo dài quá 75). Đầu ra: một cửa sổ tuổi, đại vận chọn, bảng điểm từng vận, phiếu G và một dòng cơ chế ghi mã điểm đã kích hoạt kèm quy tắc 6 hoặc 7. Cùng một lá số cho cùng một cửa sổ ở mọi lần chạy; tính xác định đã kiểm bằng hai lần chạy cho kết quả giống hệt nhau.

Lá số lập bằng lunar_python sect=1 (ngày đổi lúc 23:00), năm/tháng theo tiết khí, đại vận theo can năm âm/dương và giới — đúng quy ước của `runs/muse02/J0132/code/lap_la_so.py`. Không có giờ sinh thì luận ba trụ.

## Bước 1 — Phiếu G (tập chữ giữ trạng thái làm công)

Đảng được xác định theo hành so với nhật chủ: ấn (sinh nhật chủ), tỷ kiếp (cùng hành), thực thương (nhật chủ sinh), tài (nhật chủ khắc), quan sát (khắc nhật chủ). Căn của một đảng gồm can thấu thuộc đảng và chi căn — chi mà tàng can chứa can thuộc đảng. Một đảng thành thế khi tổng căn từ 2 trở lên hoặc có từ 2 chi phân biệt thuộc tam hợp/tam hội của hành đó trong lá số.

Sáu quan hệ làm công được đánh dấu cơ học:

1. Thực thương chế quan sát: cả hai đảng có căn và quan sát không đủ 3 chi phân biệt của tam hợp/tam hội (không thành cục khắc ngược).
2. Quan ấn tương sinh: quan sát và ấn đều có căn.
3. Thực thương sinh tài: cả hai đảng có căn.
4. Tài đảng thành thế được chế/gánh: tài thành thế và thực thương có căn hoặc thân có căn ấn/tỷ kiếp.
5. Ấn/tỷ kiếp sinh thân thành thế: ấn hoặc tỷ kiếp thành thế, hoặc chi lộc của nhật chủ có trong lá số, hoặc chi ngày là đế vượng/trường sinh của nhật chủ.
6. Hợp giữ đảng: một đảng có căn mà chi căn của nó lục hợp hoặc cùng tam hợp với một chi khác trong lá số.

G gồm các chi căn của các đảng trong quan hệ đã đánh dấu, cộng căn của thể: chi lộc, chi đế vượng/trường sinh của nhật chủ, chi căn ấn, và chi ngày nếu tàng can của nó thuộc tỷ kiếp/ấn. Nếu không đánh dấu được quan hệ nào, G dự phòng lấy căn của đảng dụng (đảng ngoài tỷ kiếp có tổng căn cao nhất) cộng căn ấn; phiếu ghi rõ "G dự phòng". Trên 30 lá số J0132, G dự phòng không kích hoạt lần nào.

Đảng dụng chính lấy theo quan hệ đầu tiên theo thứ tự 1–5 ở trên (thực thương ở quan hệ 1, ấn ở quan hệ 2 và 5, tài ở quan hệ 3 và 4). Đảng tặc lấy theo đảng đối nghịch của quan hệ chính: quan hệ 1 → quan sát; quan hệ 2 → tài; quan hệ 4 → tỷ kiếp; quan hệ 3 → ấn; quan hệ 5 → tài. Đây là cách mã hóa quy tắc 6 (tặc thần đáo vị khi cục bổ nhiều tặc ít) và quy tắc 7 (vận phá trạng thái làm công đã thành).

## Bước 2 — Điểm phá và điểm cứu giải từng vận

Điểm phá A, tính riêng phần chi vận và phần can vận:

| Mã | Điều kiện | Điểm |
|---|---|---|
| A1 | Chi vận xung một chi căn trong G | +4 mỗi căn, tối đa +8 |
| A2 | Chi vận hình, hại, xuyên (hại) hoặc phá một chi căn trong G; tự hình khi chi vận trùng chi căn thuộc Thìn/Ngọ/Dậu/Hợi | +2 mỗi căn, tối đa +6 |
| A3 | Đòn A1/A2 đánh vào chi tham gia lục hợp hoặc tam hợp với chi khác trong lá số | +2, một lần |
| A4 | Chi vận lục hợp một chi căn thuộc thể (ấn/lộc/trường sinh) trong G — hợp đi căn thể | +2 |
| A5 | Tặc thần đáo vị: chi vận hoàn thành tam hợp/tam hội đảng tặc (đủ 2 chi còn lại trong lá số) +4; bán hợp đảng tặc +2; can vận là can tặc thấu có căn trong lá số +2 | theo cột trái |
| A6 | Can vận khắc hành của đảng dụng chính, hoặc khắc ấn khi có quan hệ quan ấn tương sinh | +2 |
| A7 | Nhật chủ ở tuyệt, tử hoặc mộ tại chi vận: +2 nếu phần chi vận đã có điểm phá, ngược lại +1; bệnh địa +1 | theo cột trái |
| A8 | Chi căn bị đòn A1/A2 là chi tháng hoặc chi ngày | +1 mỗi chi phân biệt, tối đa +2 |

Điểm cứu giải R, trừ vào điểm phá:

| Mã | Điều kiện | Điểm |
|---|---|---|
| R1 | Chi vận là lộc, đế vượng hoặc trường sinh của nhật chủ | −2 |
| R2 | Can vận ấn thấu có căn −2; ấn thấu vô căn hoặc ấn tàng trong chi vận −1 | theo cột trái |
| R3 | Chi vận lục hợp một chi căn đảng trong G không phải căn thể, hoặc hoàn thành tam hợp của đảng dụng chính | −2 |
| R4 | Can vận thuộc hoặc sinh một đảng giữ G (trừ quan sát bị chế); không tính khi can đó đã kích hoạt A5 dạng can tặc | −2 |
| R5 | Can vận tỷ kiếp | −1 |
| R6 | Chi vận tàng can của một đảng trong G, trừ quan sát | −1 |
| R7 | Chi vận tàng can tỷ kiếp hoặc ấn, khi chi vận không phải lộc/đế vượng/trường sinh | −1 |

Bảng trường sinh 12 giai đoạn dùng bảng chuẩn: Giáp khởi Hợi, Ất khởi Ngọ, Bính/Mậu khởi Dần, Đinh/Kỷ khởi Dậu, Canh khởi Tỵ, Tân khởi Tý, Nhâm khởi Thân, Quý khởi Mão; can dương thuận, can âm nghịch. Bảng tàng can, xung/hình/hại/phá, lục hợp, tam hợp, tam hội và lộc nằm trong `code/u2_algo.py` và là một phần của đóng băng.

Các điểm diễn giải phải chốt vì văn bản quy tắc gốc không nói hết, và J0140 chốt chúng ở đây: A4 và R3 phân biệt theo chi bị hợp là căn thể (hợp đi, A4) hay căn đảng làm công (hợp giữ, R3); R4 tính cả can thuộc đảng giữ G chứ không chỉ can sinh đảng đó, theo ví dụ trong bảng gốc; R4 và R6 không tính quan sát vì quan sát là đảng bị chế trong quan hệ làm công, không phải đảng giữ trạng thái; A7 cho +2 khi phần chi vận đã có điểm phá bất kỳ, không chỉ A1/A2; A6 chỉ tính khắc đảng dụng chính hoặc khắc ấn trong quan hệ quan ấn, không tính khắc bất kỳ đảng nào trong G. Hai nhãn giai đoạn trong ví dụ tính tay của bản thảo trước (Ất mộ Mùi, Đinh mộ Tuất) không khớp bảng trường sinh chuẩn — theo bảng chuẩn cả hai đều là dưỡng — nên mã theo bảng chuẩn; lựa chọn vận của hai ví dụ đó không đổi.

## Bước 3 — Chọn vận và đoạn cửa sổ

Điểm ròng = A − R, tính riêng điểm ròng phần chi và phần can. Vận chọn có điểm ròng cao nhất; hòa điểm ròng thì tổng A cao hơn thắng; vẫn hòa thì lấy vận sớm hơn, đúng câu chốt của quy tắc đóng băng. Đoạn cửa sổ: điểm ròng chi > 0 và điểm ròng can ≤ 0 thì nửa sau vận [đầu + 5, cuối]; điểm ròng can > 0 và điểm ròng chi ≤ 0 thì nửa đầu vận [đầu, đầu + 4]; còn lại trọn vận [đầu, cuối]. Cơ chế ghi quy tắc 6 khi mã A5 kích hoạt ở vận chọn, ngược lại quy tắc 7.

## Chạy thử trên lá số J0132 (không xem kết cục)

Thuật toán chạy trên dữ kiện sinh của 30 người J0132 (`runs/muse02/J0132/NHAN_VAT.csv`, chỉ ngày sinh/giới/giờ sinh) và so với cửa sổ trung vị ba nhóm đã nộp (`runs/muse02/J0132/NHAN_DINH_TRUOC.csv`). Không tính tỷ lệ trúng, không mở SU_KIEN.csv. Lệnh tái lập: `python3 code/u2_algo.py --test-j0132 NHAN_VAT.csv NHAN_DINH_TRUOC.csv`.

Kết quả: trùng đại vận với trung vị ba nhóm ở **13/30 ca (43,3%)**; trùng đúng cả cửa sổ ở **7/30 ca**; độ lệch tuyệt đối trung bình của tuổi đầu là **15,2 năm** (trung vị 10 năm) và của tuổi cuối là **13,7 năm** (trung vị 10 năm). Đoạn cửa sổ: 21 ca nửa sau vận, 9 ca trọn vận, 0 ca nửa đầu vận. Hai ví dụ kiểm tra tay: NV09 thuật toán chọn Tân Dậu [34, 43], trùng cửa sổ trung vị; NV01 thuật toán chọn Canh Tuất [34, 38], khác cửa sổ trung vị Đinh Mùi [64, 68] vì Tuất đánh cả hai căn tháng và ngày trong khi Mùi xung một căn — lệch này giữ nguyên, không sửa trọng số.

Đọc kết quả đúng phạm vi: thuật toán đơn lẻ hiện tại chỉ đồng thuận với đồng thuận ba nhóm ở thiểu số ca, và độ lệch tuổi đầu trung bình hơn một đại vận. Điều này không nói thuật toán sai về kết cục — J0140 không chấm kết cục — nhưng nó cho thấy cửa sổ phụ trong phép kiểm chứng khẳng định là một quy trình dự đoán khác hẳn cửa sổ chính, nên kết quả phụ âm không thể diễn giải đơn giản là quy tắc 6/7 sai, và kết quả phụ dương sẽ là bằng chứng độc lập có giá trị. Một ca cần ghi thẳng: NV21 thuật toán chọn vận 4–13 tuổi; quy tắc đóng băng không có sàn tuổi dưới nên mã giữ nguyên, và đăng ký khẳng định phải ghi rõ vận xét bắt đầu từ vận đầu tiên.

## Giới hạn

Bước xác định G vẫn chứa lớp phán đoán có danh mục kiểm ở khâu đọc cấu trúc làm công; mã hóa cơ học ở J0140 chốt lớp phán đoán đó thành sáu điều kiện kiểm được, nhưng điều kiện "đảng đối nghịch không thành cục khắc ngược" và định nghĩa thành thế là quy ước đóng băng của J0140, không phải hằng số đo được. Trọng số A/R là quy ước rút từ văn bản quy tắc 6/7 và dạng cơ chế đã ghi ở J0117/J0132, không chỉnh theo kết cục trúng/trượt của mẫu nào. Sửa bất kỳ trọng số hay điều kiện nào sau khi xem kết quả mẫu khẳng định đều tạo một thuật toán mới cần đăng ký riêng.
