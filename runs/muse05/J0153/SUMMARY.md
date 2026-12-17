# SUMMARY J0153 — muse05 (partial: mẫu chưa đạt chuẩn n≥400/test≥200)

- Quy trình: claim tag → heartbeat busy (49bd18c) → đăng ký trước ≤10 luật
  (f20fc3e) → khóa LUAT_KHOA + DU_DOAN_TEST (a3bec25) → chấm test một lần.
- Mẫu chấm thật: test 109 ca, 94 ca có trụ Chân Thái Dương Thời; theo bài
  giau_lon n=42, hon_nhan n=9, tho n=42, tai_tieng n=67.
- **0/10 luật đạt** (precision ≥70% + n_fired ≥15 + Wilson dưới > nền + q<0,05).
- MP01 Tài Khố mở ở Chủ: 60,0% (3/5), nền 45,2%, p=0,4154. MP02 Thực chế Sát:
  57,1% (4/7), p=0,3871. MP03: 0 ca bắn. MP10 Hóa công: 46,2% (12/26), nền 45,2%.
- MP04 Lộc không xung: 28,6% (2/7) — tệ hơn nền thọ 66,7%. MP05 Ấn Khố mở:
  100% trên 1 ca bắn, coverage 2,4%.
- MP06 Tân chế Chủ → tai tiếng: 15,4% (6/39), nền 9,0%, p thô 0,0299 nhưng
  q=0,299. MP07 Chủ chế ≥2 → không tai tiếng: 92,2% nhưng nền lớp 0 là 91,0%.
- MP08/MP09 hôn nhân: n_test=9, không kết luận được (train không có lớp 0).
- Ablation: đổi giờ đồng hồ đổi trụ giờ 32/181 ca, trụ ngày 3 ca; không luật
  nào đổi trạng thái đạt. Bản v1 thô cũng 0/10 đạt.
- `verify.py` PASS: tái tạo đúng mọi số TY_LE (gồm p hoán vị 10.000 lần).
- Kết luận thẳng: trên mẫu hiện có, 10 luật cổ điển đã đăng ký **không luật
  nào vượt nền trên test khóa**. Cần bổ sung mẫu n≥400 rồi mới kiểm lại được.
