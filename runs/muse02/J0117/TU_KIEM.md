# J0117 — TU_KIEM (tự kiểm theo đăng ký trước)

| Hạng mục | Chuẩn đăng ký | Kết quả | Mức |
|---|---|---|---|
| Đăng ký trước push trước mọi bước | DANG_KY_TRUOC.md commit+push trước khi lập nhận định | Commit fea151fad538a593463409422ec5d08bf9e1f567, push trước khi chọn mẫu chi tiết | Đạt |
| Nhận định đóng băng trước đối chiếu | NHAN_DINH_TRUOC.csv push riêng, ghi commit + sha256 | Commit 25c16b57f36123060829045e3c5eff56b93060dd; sha256 3a6ba57340308d2f5f045567795e60ee7a4caa95c949220d868a8fc09ab7e086; nhóm chấm chỉ làm sau commit này | Đạt |
| Mẫu ≥24 người ít nổi tiếng, đã mất | ≥24 | 27 người, ba danh sách 9+9+9, nhật ký duyệt đầy đủ trong hồ sơ làm việc | Đạt |
| Ít nhất 8 nữ | ≥8 | 9 nữ (danh sách A) | Đạt |
| Ít nhất 8 người sinh sau 1930 | ≥8 | 9 người (2 danh sách A, 7 danh sách B) | Đạt |
| Không dùng lại người J0084/J0085/J0107/J0113/đối chứng J0108 | Loại trừ toàn bộ | Không trùng người nào; nhật ký duyệt ghi rõ không gặp người loại trừ trong đoạn duyệt | Đạt |
| Ưu tiên giờ sinh; không giờ thì 3 trụ ghi riêng | Giờ mức (a)/(b) mới dùng | 0/27 có giờ tin cậy; cả 27 luận 3 trụ và ghi riêng từng ca | Một phần (ưu tiên giờ không đạt được do mẫu không có hồ sơ giờ) |
| Mệnh đề cố định U1–U4 + 2 câu đối chiếu | Mỗi người đủ U1–U4, F1, F2 | 27×6 = 162 mệnh đề chính + 66 mệnh đề nhạy ngày sinh; cửa sổ ≤10 năm kiểm bằng script | Đạt |
| Quy tắc chọn cửa sổ tuân thủ | U3 trong khung 15–60; U2 trước 75 | 3 cửa sổ U3 bắt đầu trước 15 (NV13, NV15, NV18); U2 đều khởi trước 75 | Một phần (sai lệch người luận, chấm nguyên trạng) |
| Tỷ lệ nền + nền chéo | Nền chéo cho U; max(p,1−p) cho F | Đủ; nền chéo gộp 15,8% trên 2392 cặp | Đạt |
| Hoán vị ≥1000, seed cố định, kiểm lại phân vị 95% | 1000 lần, seed 20261217 | Đủ; chạy lại cùng seed cho phân vị 95% khớp 21,7% | Đạt |
| Tiêu chí vượt nền áp đúng đăng ký | Gộp U > nền chéo VÀ p < 0,05 | 21,7% > 15,8% nhưng p = 0,0549 → kết luận không vượt nền, không đổi tiêu chí hậu nghiệm | Đạt |
| Mẫu chấm được gộp U ≥60 | ≥60 | 92 | Đạt |
| U3 đủ dữ kiện | Chấm được phần lớn mẫu | Chỉ 11/27 chấm được (16 KHONG_KIEM_DUOC) | Chưa đạt (giới hạn dữ kiện, ghi ở KHOANG_TRONG) |
| Biến thể cùng cấu hình ≥3 ca/cấu hình | BANG_BIEN_THE đủ | 4 cấu hình, mỗi cấu hình 5–7 ca kèm yếu tố phân biệt | Đạt |
| Thực chiến có bước cụ thể + ví dụ giả định | THUC_CHIEN đủ | 7 bước, 3 ví dụ giả định kèm điều kiện phủ định | Đạt |
| Nguồn hợp pháp, URL nguyên văn | Wikipedia/cơ quan/học thuật; không LibGen/Anna's Archive/Scribd | Đủ; mọi sự kiện trong SU_KIEN.csv kèm URL copy từ kết quả công cụ | Đạt |
| Không sửa nhận định sau đối chiếu | Đóng băng tuyệt đối | Không sửa; mọi độ nhạy chạy trên nhận định đã đóng băng | Đạt |
| Mức mù ghi thẳng | Ghi mức mù đạt được | Người luận/nhóm chấm mù lẫn nhau; điều phối viên biết danh tính — ghi ở KHOANG_TRONG mục 8 | Một phần |

## Kết luận tự kiểm

Phép thử đạt chuẩn đăng ký ở các hạng mục quyết định tính tiền cứu (đăng ký trước, đóng băng nhận định, hoán vị có seed kiểm lại, tiêu chí áp nguyên trạng). Hai điểm chưa đạt/một phần ảnh hưởng diễn giải: không có ca nào có giờ sinh, và U3 thiếu dữ kiện hôn nhân ở 16/27 ca. Kết luận khoa học của đề — không vượt nền, tín hiệu J0084 không lặp lại theo tiêu chí đăng ký — đứng vững qua các độ nhạy đã đăng ký (dịch cửa sổ, loại chưa từng cưới, mốc đỉnh thay thế, ngày sinh thay thế, loại biến cố biên giới).
