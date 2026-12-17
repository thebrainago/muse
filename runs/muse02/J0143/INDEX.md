# J0143 — INDEX

J0143 chạy kiểm chứng khẳng định U2 (Manh Phái, cổng G1) theo đăng ký trước của J0140 với n = 120: kết quả KHÔNG ĐẠT (7/120 = 5,8% so nền chéo 5,9%, p = 0,5674). Theo đăng ký, chương trình G1 đóng lại.

## File nộp

- `SUMMARY.md` — tóm tắt ≤30 dòng và kết luận vùng không đạt.
- `DANG_KY_TRUOC.md` — đăng ký J0140 chốt n = 120, push riêng tại c13ea31833eb7ad7548bd04acb579635581ff8ca trước chọn mẫu.
- `NHAN_DINH_TRUOC.csv` — 411 dòng dự đoán (U2 chính trung vị ba nhóm, U4 đối chứng, U2 phụ thuật toán kèm phiếu G + bảng điểm), push riêng tại 2bd6d253323d2510736b1412c34674760f3c1d08 trước thu sự kiện.
- `NHAN_VAT.csv` — 120 người: mã NV, tên, giới, ngày/giờ/nơi sinh, tứ trụ, khung, thứ tự duyệt, năm mất, URL ngày sinh, mốc nghề, ghi chú biến thể.
- `SU_KIEN.csv` — biến cố thật từng dòng: năm, tuổi, loại, cờ danh mục chính/phụ theo định nghĩa chặt, mô tả, URL; kèm dòng đỉnh nghề và ghi chú.
- `CA.md` — hồ sơ từng ca: lá số, cửa sổ + cơ chế, biến cố, chấm.
- `CHAM_DIEM.md` — bảng chấm 120 ca (U2 chính, thuật toán, U4).
- `TY_LE.md` — tỷ lệ, nền chéo, hoán vị, vùng kết luận, phân tích phụ.
- `SO_SANH_J0117_J0132.md` — đối chiếu ba mẫu tiền cứu và phân loại lại theo danh mục chặt.
- `BANG_BIEN_THE.md` — cùng cấu hình vận, kết cục khác nhau.
- `THUC_CHIEN.md` — cách dùng quy tắc U2 sau kiểm chứng (không luận cửa sổ biến cố).
- `KHOANG_TRONG.md` — khoảng trống đo lường/quy trình và điểm phân loại biên.
- `TU_KIEM.md` — tự kiểm: trình tự đóng băng, mức mù, kiểm tra số liệu, giới hạn.
- `THONG_TIN_NGUON.md` — nguồn đầu vào, khung mẫu, dữ kiện sinh/sự kiện, thống kê.
- `NOTES.md` — commit đăng ký/nhận định + sha256, quyết định xử lý.
- `MANIFEST.json` — kê khai đầu vào/đầu ra schema `muse-manifest/1`, job_type `kiem-chung-u2-manh-phai`.
- `code/lap_la_so.py` — lập lá số, gán mã NV seed 20261220, sinh bản tóm tắt ẩn danh.
- `code/u2_algo.py` — thuật toán đơn lẻ đóng băng của J0140 (không sửa).
- `code/build_predictions.py` — trung vị ba nhóm, dựng NHAN_DINH_TRUOC.csv.
- `code/phan_loai_lai.py` — phân loại lại sự kiện J0117/J0132 theo danh mục chặt.
- `code/thong_ke.py` — nền chéo, hoán vị, vùng kết luận, phân tích phụ, gộp ba mẫu.

## Đầu vào

`runs/muse02/J0140/` (đăng ký, thuật toán, khung mẫu); `runs/muse02/J0117/`, `runs/muse02/J0132/`, `runs/muse02/J0009/`, `runs/muse02/J0084/`, `runs/muse02/J0107/`, `runs/muse05/J0123/`; bốn trang danh sách Wikipedia chụp 2026-12-17; nguồn tiểu sử công khai từng ca (URL ở NHAN_VAT.csv/SU_KIEN.csv). Commit đầu vào ghi trong MANIFEST.json.
