# J0107 — Ghi chú phương pháp và đăng ký trước

## Đăng ký nhận định trước

- File NHAN_DINH_TRUOC.csv gồm 192 nhận định nhị phân (24 nhân vật × 8 câu Q1–Q8), đóng băng lúc **2026-12-16 01:52:00 +07**, trước khi mở tiểu sử để đối chiếu.
- SHA-256 của NHAN_DINH_TRUOC.csv tại thời điểm đóng băng: `db23db94d75255e46df60185cff0d707a083f96f755360021bb0547b60a44d15`.
- Nhận định trích từ bảng máy đọc được của ba file luận đoán mù (đóng băng 01:47–01:50 +07 cùng ngày); không nhận định nào sửa sau đăng ký. CHAM_DIEM.md đối chiếu trực tiếp với file đã băm.

## Quy ước lập lá số và chấm

- lunar_python sect=1, năm từ Lập Xuân, tháng theo tiết khí; đại vận theo âm dương năm can + giới; tuổi sự kiện tính tuổi tròn.
- Nhóm giờ chưa chắc (NV06, NV07, NV08, NV10, NV12, NV18, NV20, NV21) luận và chấm trên 3 trụ; đại vận tính theo ngày sinh với giờ trưa làm mốc khởi vận xấp xỉ.
- NV12 mất tích 2/7/1937: Q5/Q6 tính theo 1937 (tuyên bố tử vong 1939 ghi kèm trong CHAM_DIEM.md).
- NV21-Q3 không kiểm được: danh tính cha ruột tranh cãi, không xác định được năm mất; loại khỏi mẫu số.
- Q8 phân loại theo nghề chiếm phần lớn sự nghiệp/danh tiếng chính; ca biên NV01, NV10, NV12, NV19, NV20 ghi lý do trong CHAM_DIEM.md.

## Thống kê

- Tỷ lệ nền từng câu = max(p, 1−p) trên mẫu chấm được của câu đó; nền gộp = trung bình có trọng số theo n từng câu.
- Hoán vị: xáo trộn vector nhận định giữa các nhân vật 1000 lần, seed 20261216; p hoán vị tính theo (số lần tỷ lệ hoán vị ≥ tỷ lệ thật + 1)/1001.
- Kiểm định nhị thức một phía P(X ≥ k) với p = nền và p = 0,5.
- Mã NV gán theo xáo trộn seed 20261216 trước khi luận mù.

## Giới hạn ghi nhận

Ba người luận phụ trách ba nhóm nhân vật khác nhau; khác biệt giữa nhóm luận (đặc biệt Q7) là nhiễu người luận chưa tách được. Kết luận không vượt nền là kết luận của vòng nghiệm lý này với bộ câu hỏi và cách luận này; không sửa quy tắc trên cùng mẫu rồi chấm lại.
