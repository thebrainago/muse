# J0154 — ĐĂNG KÝ TRƯỚC: tiêu chí kiểm toán, so sánh đợt 1–2 và đánh giá lift

Alias: muse05. Viết 2026-12-17 ~12:17Z, commit riêng trước khi chạy kiểm toán
bằng code. **Ghi chú trung thực**: cùng worker này vừa thực hiện J0153 nên số
test của J0153 đã biết; đăng ký này cố định *tiêu chí tổng hợp* trước các phép
tính kiểm toán/so sánh mới, chứ không phải mù hoàn toàn. Không có luật mới nào
được tạo hay chọn trong job này.

## Câu hỏi tổng hợp

1. Đợt 2 (J0151 engine, J0152 mẫu, J0153 kiểm định) có đáng tin về quy trình
   hơn đợt 1 (J0145–J0150) không — đăng ký trước, khóa luật, chấm test một lần,
   kiểm sha256, chạy lại được?
2. Có luật nào đạt chuẩn promote (test khóa: precision ≥70%, n_fired ≥15, cận
   dưới Wilson 95% > nền, FDR q<0,05) không?
3. Nếu không, có đặc trưng/luật cổ điển nào có **lift thật, lặp lại được** theo
   tiêu chí (b) của đề: q<0,10 ở đợt 2, **hoặc** lift +5 đến +15 điểm phần trăm
   so với nền **cùng hướng** ở ≥2 bài toán/lĩnh vực, hoặc ở cả đợt 1 lẫn đợt 2?
   Lift chỉ có trên train, đổi dấu ở test, hoặc chỉ xuất hiện sau dò nhiều luật
   bị xếp là nhiễu.

## Đầu vào được phép

- Đợt 1: `runs/muse05/J0145`, `runs/muse07/J0146`, `runs/muse05/J0147`,
  `J0148`, `J0149`, `J0150` (SUMMARY/MANIFEST của chính các job đó).
- Đợt 2: `runs/muse05/J0151`, `J0152`, `J0153` (J0153 partial, nộp cùng lượt
  trước job này: commit 13c0a59), `shared/manhphai_v2.py`,
  `shared/datasets/adb_master_400.csv`.
- Không sửa kết quả job khác; không ghi vào huyen-hoc; không tạo luật mới.

## Kiểm toán sẽ chạy bằng code (`code/audit.py`)

- Unit test J0151: `python3 -m unittest test_manhphai_v2` trong `shared/`.
- `verify.py` của J0153 chạy lại từ thư mục job J0153.
- Đối chiếu sha256 + bytes trong MANIFEST của J0151/J0152/J0153 với file thật.
- Lịch sử git của J0153: commit thêm `DANG_KY_TRUOC.md` < commit thêm
  `DU_DOAN_TEST.csv`/`LUAT_KHOA.md` < commit chứa `TY_LE.md`/`results.json`.
- Đếm số luật trong `LUAT_KHOA.md` (phải ≤10) và số phép kiểm chính trong
  `results.json` của J0153 (10).
- Tính lift từng luật J0153: precision − nền trên test và trên train (cùng
  hướng dự đoán), kèm q đã có trong results.json.

## Quy tắc kết luận (cố định trước khi chạy audit.py)

- Promote (vào `ready/`) chỉ khi đạt cả 4 điều kiện nghiêm ở mục 2 **và** qua
  kiểm toán không có lệch trọng yếu.
- Lift thật lặp lại được chỉ khi thỏa tiêu chí (b) ở mục 3 với số liệu test
  (không dùng train đơn thuần, không dùng luật không khóa).
- Mọi lệch kiểm toán ghi vào `KIEM_TOAN.md`, kể cả lệch nhỏ; không sửa file
  của job khác để "làm đẹp" số.
