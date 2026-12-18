# HUONG_DAN — Cách chạy J0172

Yêu cầu: Python 3.10+ (chỉ thư viện chuẩn, không cần pip install).

```bash
cd J0172
python3 manhphai_validator.py --register   # 1) đăng ký trước (sinh DANG_KY_TRUOC.md)
python3 manhphai_validator.py              # 2) chấm 15 luật, sinh kết quả + báo cáo
python3 -m unittest discover -s tests -v   # 3) unit tests
```

- Bước 2 kiểm sha256 của `LUAT_15.md` và `code/laws.py` so với
  `DANG_KY_TRUOC.md`; nếu file luật đã đổi sau đăng ký, pipeline từ chối chạy
  (mã thoát khác 0). Muốn đổi đặc tả: sửa, chạy lại `--register`, ghi lý do
  vào NOTES.md — và hiểu rằng đăng ký lại sau khi đã thấy kết quả làm mất
  tính "trước" của đăng ký.
- Đầu ra sinh tự động: `dataset.csv` (DU_LIEU_MO_PHONG), `KET_QUA.csv`,
  `KET_QUA.json`, `SUMMARY.md`, `TONG_HOP.md`. Mọi số trong báo cáo do code
  tính từ lần chạy đó.
- Chia train/test: phân tầng theo tổng số nhãn dương, thứ tự tất định theo
  sha256(id), khoảng 20% vào test; cổng chấm trên test, precision của train
  ghi kèm trong KET_QUA để đối chiếu. Phân tầng đồng thời theo cả 10 cột nhãn
  là không khả thi (tầng quá nhỏ) nên dùng tổng nhãn làm proxy — giới hạn
  này ghi ở KHOANG_TRONG.md.
- Tùy chọn `--n` đổi cỡ mẫu mô phỏng (mặc định theo DANG_KY_TRUOC.md).
- Dùng như thư viện: `from code.bazi import four_pillars`,
  `from code.laws import evaluate_all`, `from code.stats import evaluate_law`.
  `four_pillars(datetime_naive, tz_offset_hours)`; ngày đổi lúc 23:00 địa
  phương, năm/tháng theo tiết khí (kinh độ Mặt Trời Meeus rút gọn).
- Thay dữ liệu thật (tương lai): giữ nguyên đặc tả + đăng ký trước, thay hàm
  sinh dữ liệu bằng bộ ca thật có URL nguồn từng ca, nhãn khách quan định
  nghĩa trước; không sửa luật sau khi thấy kết quả.
