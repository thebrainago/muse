# J0108 — Tự kiểm

| Yêu cầu của đề | Đánh giá | Chứng cứ |
|---|---|---|
| Chuyển 75 nhận định J0084 thành nhị phân giữ ý gốc, bảng ánh xạ | Đạt | ANH_XA_NHAN_DINH.csv 75 dòng J0084; kiểm tra trung thực: Trúng gốc → đúng 7/7, Trượt gốc → sai 5/6 trên 25 dòng truy được |
| J0085 cả 17 ca kể cả 8 ca chưa chấm | Đạt | 54 nhận định phần 1 + 41 khẳng định trích phần 2, ghi rõ hồi tố |
| Chấm lại theo tiểu sử có URL | Đạt | Bảng sự kiện 32 người kèm URL; CHAM_LAI.md |
| Tỷ lệ nền từng câu hỏi max(p,1−p) mẫu gộp + nền 50% | Đạt kèm ghi chú | TY_LE_NEN.md ghi cả nền max(p,1−p), nền 50% và nền chéo; giải thích vì sao max(p,1−p) suy biến với mệnh đề khẳng định |
| Hoán vị ít nhất 1000 lần, seed cố định, trung bình + phân vị 95% | Đạt | Seed 20261216; gộp TB 48,3%, p95 53,8%; từng bộ ca riêng |
| Nhóm đối chứng ít nhất 10 người ít nổi tiếng, cùng bộ câu hỏi | Đạt | DOI_CHUNG.csv 12 học giả, luận đoán mù Q1–Q8 đóng băng trước chấm, ghi giới hạn |
| So tỷ lệ trúng với nền và hoán vị, kết luận thẳng | Đạt | G1 chưa đạt: J0084 vượt hoán vị nhờ mệnh đề ứng kỳ, J0085 hồi tố không tính, J0107 + đối chứng không vượt nền |
| Thực chiến cách đọc tỷ lệ trúng kèm nền | Đạt | THUC_CHIEN.md 3 câu hỏi bắt buộc, quy trình, 2 ví dụ giả định |
| Kiểm chứng tiền cứu độc lập vòng mới | Chưa đạt | Cần vòng mệnh đề ứng kỳ đăng ký trước trên mẫu ít nổi tiếng; J0108 là kiểm định lại, không thay thế vòng đó |
| Tách nhiễu người luận khỏi nhiễu quy tắc | Chưa đạt | J0084 ba người luận ba nhóm; chưa luận chéo |

Kết quả chính: bằng chứng hỗn hợp. Tín hiệu duy nhất vượt hoán vị ở thiết kế mù là mệnh đề ứng kỳ của J0084; mọi nghiệm lý câu hỏi cố định đăng ký trước đều không vượt nền.
