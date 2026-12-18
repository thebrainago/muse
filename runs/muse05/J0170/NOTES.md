# NOTES — J0170

- Chỉ dùng dữ liệu/code đã có trong runs/muse05/J0157, J0158 (dataset.csv =
  dataset_n400.csv, charts_features.csv sao nguyên từ J0158), J0168 tham
  khảo phương pháp. Không tải nguồn ngoài; pyswisseph cài từ PyPI trong
  venv để chạy engine/test/verify (pip install pyswisseph).
- Thứ tự bắt buộc đã giữ: tái lập J0158 → kiểm engine → chẩn đoán/power →
  thiết kế luật + DANG_KY_TRUOC.md → commit/push checkpoint 7af5959 →
  mới chấm v2 vs fixed và N01–N10. Không sai lệch thực thi so với đăng ký.
- Ca Authority Sacral/Self-Projected/Mental/Ego/Lunar trong test là ca
  tổng hợp kiểm logic trên tập trung tâm tự dựng, không phải lá số tham
  chiếu thật; 7 lá tham chiếu thật lấy nguyên kỳ vọng J0157.
- Hoán vị nhãn 10.000 lần/luật, xáo ngày sinh 10.000 lần, seed cố định
  trong code/score.py; verify.py tái tạo đúng KET_QUA.json (VERIFY OK) và
  test_hd_v2_fixed.py đạt 22/22 trước khi nộp.
- status done: đủ mọi đầu ra đề yêu cầu; kết quả âm tính (0 luật qua cổng)
  là kết quả thật, không phải thiếu việc.
