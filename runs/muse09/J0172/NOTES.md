# NOTES — Ghi chú thực thi J0172

- Quyết định dữ liệu: DU_LIEU_MO_PHONG **null thuần** (nhãn Bernoulli độc lập
  với tứ trụ/luật, seed cố định trong DANG_KY_TRUOC.md). Tín hiệu cấy chỉ nằm
  trong unit test `test_gate_planted_signal_passes` để chứng minh pipeline
  phát hiện được tín hiệu khi có; dataset chính không cấy tín hiệu, nên kỳ
  vọng đúng là các luật không qua cổng một cách hệ thống.
- Chỉ dùng thư viện chuẩn Python (math/random/hashlib/csv/json/unittest);
  Fisher exact, Wilson, bootstrap, hoán vị, BH, odds ratio, Cohen's h tự cài
  và kiểm chứng bằng giá trị tính tay trong tests.
- Kinh độ Mặt Trời: công thức Meeus rút gọn, sai số điển hình ~0,01°. Test
  Lập Xuân 2024 đối chiếu mốc công bố ~2024-02-04 16:27 giờ Bắc Kinh với
  dung sai 1 giờ (kết quả thật trong TEST_REPORT.md / output tests).
- Quy ước ngày đổi 23:00, năm đổi Lập Xuân, tháng theo tiết; không DST,
  không giờ Mặt Trời thật theo kinh độ.
- Xuyên (6 cặp của đề) trùng lục hại cổ điển: giữ một khái niệm, ghi rõ ở
  LUAT_15.md thay vì giả vờ tách hai.
- Không trích nguyên văn nguồn nào; xem NGUON.md.
- Mọi số thống kê trong SUMMARY.md/TONG_HOP.md do manhphai_validator.py sinh
  từ KET_QUA; TEST_REPORT.md sinh từ output thật của unittest.
- Nếu sửa LUAT_15.md hoặc code/laws.py sau đăng ký, pipeline từ chối chạy;
  đăng ký lại phải ghi lý do tại đây. (Chưa có lần đăng ký lại nào.)
