# SUMMARY — J0172 (DU_LIEU_MO_PHONG)

- Bộ khung kiểm định 15 luật Manh Phái, dữ liệu mô phỏng null thuần
  n=800 (train 640, test 160), seed 20261218.
- Nhãn độc lập với luật: kết quả chỉ kiểm thử khung, KHÔNG phải
  bằng chứng về luật thật.
- Luật qua cổng định sẵn trên test: 0/15.
- Precision/coverage/q từng luật: xem KET_QUA.csv và TONG_HOP.md.
- Đăng ký trước: DANG_KY_TRUOC.md (sha256 đặc tả, pipeline từ chối
  chạy nếu file luật đổi sau đăng ký).
- Chạy: python3 manhphai_validator.py --register rồi
  python3 manhphai_validator.py; tests: python3 -m unittest discover -s tests
- Khoảng trống chính: chưa có dữ liệu thật có giờ sinh + nhãn khách
  quan; đại vận chưa mô hình hóa (KHOANG_TRONG.md).
