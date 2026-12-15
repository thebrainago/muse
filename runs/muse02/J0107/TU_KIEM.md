# J0107 — Tự kiểm

| Yêu cầu của đề | Đánh giá | Chứng cứ |
|---|---|---|
| Ít nhất 20 nhân vật đã mất, ngày sinh công khai, ưu tiên có giờ sinh | Đạt | NHAN_VAT.csv 24 người, 16 giờ chắc mức a/b, 8 giờ chưa chắc luận 3 trụ |
| Ít nhất 6 nữ, ít nhất 6 sinh sau 1900 | Đạt | 12 nữ; 15 người sinh sau 1900 |
| Không dùng lại nhân vật J0084/J0085/J0098 | Đạt | Danh sách 24 người không trùng ba danh sách loại trừ |
| Nhận định nhị phân đăng ký trước, cùng bộ câu hỏi, ít nhất 4 câu/người | Đạt | 8 câu Q1–Q8 cho cả 24 người, 192 nhận định |
| Ghi NHAN_DINH_TRUOC.csv và mã băm sha256 vào NOTES.md trước khi đối chiếu | Đạt | NOTES.md ghi sha256 và thời điểm đóng băng 2026-12-16 01:52 +07, trước khi chấm |
| Không sửa nhận định sau đăng ký | Đạt | CHAM_DIEM.md đối chiếu trực tiếp với CSV đã băm |
| Tỷ lệ nền từng câu + nền 50% | Đạt | TY_LE.md bảng từng câu kèm kiểm định nhị thức |
| Phép hoán vị 1000 lần, seed cố định, trung bình và phân vị 95% | Đạt | TY_LE.md: seed 20261216, TB 53,2%, p95 57,6%, p = 0,44 |
| So sánh và kết luận thẳng vượt nền hay không | Đạt | Kết luận KHÔNG VƯỢT NỀN: 53,9% so với nền gộp 72,3% |
| Ghi riêng nhóm giờ chắc và nhóm không giờ | Đạt | TY_LE.md bảng theo nhóm: 53,9% và 54,0%, cả hai dưới nền |
| Bảng biến thể ít nhất 4 cấu hình, mỗi cấu hình ít nhất 3 ca | Đạt | BANG_BIEN_THE.md 5 cấu hình, 4–6 ca mỗi cấu hình |
| Thực chiến kèm ví dụ giả định | Đạt | THUC_CHIEN.md quy trình 6 bước, 3 lá số giả định kèm điều kiện phủ định |
| Mọi dữ kiện sinh có URL | Đạt | NHAN_VAT.csv cột URL; THONG_TIN_NGUON.md |
| Kiểm chứng độc lập bởi bên ngoài | Chưa đạt | Ba người luận mù và ba người chấm độc lập trong quy trình, nhưng chưa có bên ngoài lặp lại; nhiễu người luận chưa tách khỏi nhiễu quy tắc |
| Mẫu đại diện dân số | Chưa đạt | Mẫu người nổi tiếng đã mất; kết luận giới hạn trong mẫu, nhóm đối chứng ở J0108 |

Kết quả chính ghi nhận trung thực: phương pháp không vượt nền trong nghiệm lý này. Số trúng tập trung ở các câu mà hướng phổ biến đã cho sẵn phần lớn đáp án; hai câu Q3 và Q6 dưới nền hơn 35 điểm phần trăm do luận đoán quá tay dấu hiệu cha mất sớm và thọ 80+.
