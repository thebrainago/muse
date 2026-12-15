# J0117 — SUMMARY

**Đề**: Manh Phái — tiền cứu tín hiệu ứng kỳ của J0084 trên mẫu ít nổi tiếng, đăng ký trước (G1).

**Thiết kế**: 27 người đã mất ít nổi tiếng (9 nữ khoa học, 9 kỳ thủ cờ vua, 9 giáo sư Việt Nam; 9 nữ, 9 người sinh sau 1930; cả 27 lá số 3 trụ vì không có giờ sinh tin cậy). Mỗi người 4 mệnh đề cửa sổ đại vận cố định (U1 tuổi mất, U2 biến cố lớn bất lợi, U3 biến cố hôn nhân, U4 đỉnh nghề) + 2 câu cố định đối chiếu (F1 mất trước 70, F2 từng ly hôn). Đăng ký trước push tại commit fea151f; nhận định mù đóng băng tại commit 25c16b5 (sha256 3a6ba573…) trước khi đối chiếu tiểu sử.

**Kết quả chính**:

- Gộp U1–U4: **20/92 = 21,7%** trúng, so nền chéo **15,8%** (379/2392 cặp), hoán vị 1000 lần seed 20261217: trung bình 15,9%, phân vị 95% 21,7%, **p = 0,0549**.
- Tiêu chí vượt nền đã đăng ký (gộp U > nền chéo VÀ p < 0,05): **không đạt** → **KHÔNG VƯỢT NỀN. Tín hiệu ứng kỳ của J0084 không lặp lại.**
- Theo loại: U1 tuổi mất 2/27 = 7,4% (nền chéo 15,4%, p = 0,94 — thất bại rõ, thành phần mạnh nhất của J0084 đảo ngược); U2 biến cố 9/27 = 33,3% (nền chéo 10,5%, p = 0,003 — thành phần duy nhất vượt hoán vị, đứng vững sau độ nhạy loại biến cố biên giới: 25,9%, p = 0,007); U3 hôn nhân 2/11 = 18,2% (nền chéo 19,2%, chỉ 11/27 ca chấm được); U4 đỉnh nghề 7/27 = 25,9% (nền chéo 20,2%, p = 0,25).
- Câu cố định: F1 9/27 = 33,3% (nền 59,3%); F2 10/25 = 40,0% (nền 92,0%) — đều dưới nền.
- Độ nhạy: dịch cửa sổ ±2 năm không đổi (21,7%); loại chưa từng cưới khỏi U3: 22,2%; mốc đỉnh thay thế: 17,4%; ngày sinh thay thế không cứu kết quả; loại biến cố biên giới: 19,6%, p = 0,159.

**Kết luận cho G1**: cổng G1 vẫn chưa đạt. Bằng chứng còn lại đáng theo đuổi là riêng cửa sổ biến cố bất lợi theo vận phá làm công (U2), cần phép thử tiền cứu mới với U2 làm tiêu chí chính, định nghĩa biến cố chặt và mẫu có ghi chép biến cố đầy đủ. Cửa sổ tuổi mất theo quy tắc hiện tại không dùng được (7,4%, dưới ngẫu nhiên).

**Hồ sơ**: DANG_KY_TRUOC, NHAN_VAT (27 ca), NHAN_DINH_TRUOC (228 dòng gồm 66 dòng nhạy ngày sinh), SU_KIEN, CA (27 ca chi tiết), CHAM_DIEM, TY_LE, SO_SANH_J0084, BANG_BIEN_THE (4 cấu hình), THUC_CHIEN, KHOANG_TRONG, TU_KIEM, INDEX, THONG_TIN_NGUON, NOTES, MANIFEST.
