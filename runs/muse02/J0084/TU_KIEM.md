# J0084 — Tự kiểm

Đối chiếu từng yêu cầu của đề bài J0084 với sản phẩm nộp. Đánh giá: đạt / một phần / chưa đạt, kèm chứng cứ file.

| Yêu cầu | Đánh giá | Chứng cứ |
|---|---|---|
| Ít nhất 15 nhân vật chính trị/quân sự có ngày sinh công khai kèm URL | Đạt | NHAN_VAT.csv 15 dòng, mọi ô URL đầy; THONG_TIN_NGUON.md |
| Giờ sinh chỉ dùng khi nguồn ghi rõ; thiếu giờ luận 3 trụ, không kết luận phụ thuộc giờ | Đạt | CA.md ghi 3 trụ cho NV01–NV04, NV08–NV10, NV15; KHOANG_TRONG.md phân tầng giờ |
| Tứ trụ theo tiết khí, năm từ Lập Xuân; đại vận theo âm dương năm can + giới | Đạt | CA.md khối đại vận từng ca; NOTES.md ghi quy ước lunar_python sect=1 |
| Luận đoán trước, ghi lại, rồi mới đối chiếu tiểu sử | Đạt | Luận đoán mù đóng băng 2026-12-16 01:04–01:06 +07 trước khi chấm; CA.md giữ nguyên văn nhận định kèm điều kiện phủ định |
| Mỗi nhân vật 4–6 nhận định kiểm chứng được phủ tài/quan, nghề, hôn nhân, biến cố + năm, lục thân | Đạt | 5 nhận định × 15 = 75, mỗi nhận định có năm/khoảng tuổi, cơ chế, điều kiện phủ định |
| Chấm trúng / một phần / trượt / không kiểm được / không đặc hiệu; nhận định chung chung không tính trúng | Đạt | CHAM_DIEM.md 75 dòng chấm theo đúng điều kiện phủ định; 0 nhận định không đặc hiệu vì mọi nhận định đều đặc hiệu |
| Tỷ lệ trúng theo lĩnh vực và ứng kỳ năm dự đoán so với năm thật | Đạt | TY_LE.md tính bằng script từ CHAM_DIEM.md: trúng chặt 24,0%, mở rộng 80,0%; cột năm từng dòng trong CHAM_DIEM.md |
| Ít nhất 4 cấu hình, mỗi cấu hình ít nhất 3 ca khác kết quả trong bảng biến thể | Đạt | BANG_BIEN_THE.md 5 cấu hình, mỗi cấu hình 4–6 ca kèm bản lề |
| File khoảng trống | Đạt | KHOANG_TRONG.md |
| Thực chiến cho người sống, không chỉ báo cáo số liệu | Một phần | THUC_CHIEN.md có quy trình, câu hỏi kiểm chứng, 3 lá số giả định kèm điều kiện phủ định; chưa có nghiệm lý tiến cứu trên người sống để kiểm chứng quy trình |
| Kiểm chứng độc lập | Chưa đạt | Luận đoán mù và chấm điểm do các người luận/chấm khác nhau thực hiện trong cùng quy trình, nhưng chưa có bên ngoài lặp lại độc lập; mẫu không có nhóm đối chứng |
| Độ tin cậy giờ sinh | Một phần | Chỉ 3/15 ca có giờ tầng giấy tờ/ghi chép đương thời; 8/15 thiếu giờ chắc — đã ghi rõ và luận 3 trụ, nhưng trần kiểm chứng của quy tắc trụ giờ chưa đạt |

Kết quả chính cần ghi nhận trung thực: trúng chặt 18/75 (24,0%), trúng một phần 42/75 (56,0%), trượt 15/75 (20,0%). Lĩnh vực mạnh nhất là biến cố lớn ở mức khung thập niên; yếu nhất là tài/nghề ở mệnh đề sở hữu và trần cấp bậc quan. Ba lỗi hệ thống: ứng kỳ đỉnh quyền lệch 5–20 năm, năm cha/mẹ mất lệch lớn, mệnh đề tài sở hữu gán cho người sống thanh bần. Các lỗi này được ghi vào THUC_CHIEN.md như điều chỉnh bắt buộc, không che giấu trong tỷ lệ mở rộng.
