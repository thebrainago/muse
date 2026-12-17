# J0153 — KHOANG_TRONG (muse05): những gì chưa đủ / chưa đối chiếu được

- **Bộ mẫu thiếu chuẩn của đề**: J0152 partial n=213 (<400), test=109 (<200).
  Sau lọc ca có nhãn từng bài và có trụ Chân Thái Dương Thời: giau_lon test
  n=42, hon_nhan n=9, tho n=42, tai_tieng n=67. Mọi kết luận đều trên mẫu nhỏ;
  vì vậy job nộp `partial`. Muốn kiểm lại đúng chuẩn cần J0152 bổ sung ca
  (astro.com bị Cloudflare chặn ở chu kỳ J0152).
- **hon_nhan không kiểm được**: test chỉ 9 ca có nhãn (6 lớp 1, 3 lớp 0);
  train không có ca lớp 0 nào sau lọc. MP08/MP09 vô hiệu lực thống kê.
- **tai_tieng dương rất ít**: test 6 ca lớp 1 (trước lọc trụ). Precision của
  luật hướng →1 (MP06) dao động mạnh; luật hướng →0 (MP07) chỉ ăn theo nền 91%.
- **32/213 ca thiếu trụ** (thiếu tọa độ nơi sinh trong nguồn J0152) bị loại
  khỏi phân tích chính; cột trụ giờ đồng hồ cũng trống ở các ca này nên
  ablation giờ đồng hồ dùng cùng tập ca.
- **MP03 không bắn ca nào** trên test ở cả 3 biến thể: điều kiện "cướp tài +
  không chế công của Chủ" quá chặt so với dữ liệu. Đây là luật chết ở mẫu này,
  không phải bằng chứng cổ điển sai đúng.
- **Nguồn sách theo trang**: đăng ký trích theo mục lục/ví dụ như J0151 đã ghi
  (`manh-phai-trung-cao-cap-giang-nghia` mục 作功 tr.36–38 bản mục lục;
  `manh-phai-2022-bac-kinh-cao-cap` ví dụ 穿/沖/合做功; định nghĩa trong
  `runs/muse05/J0151/QUY_UOC.md`). Chưa đối chiếu trang riêng cho từng luật
  MP01–MP10 trong đợt này — không bịa thêm số trang.
- **MP02 lệch khái niệm**: phát biểu cổ điển nói quyền/thành tựu, bài toán có
  sẵn chỉ có giau_lon nên dùng giàu lớn làm proxy thành tựu (đã ghi trong đăng
  ký). Nếu có nhãn quyền/chức vụ riêng, MP02 cần kiểm lại đúng bài của nó.
- **Định nghĩa Thể của engine là một lựa chọn** (J0151 `QUY_UOC.md` §3 ghi rõ
  còn cách hiểu khác theo vị trí). MP06 (phản cục vào Thể) phụ thuộc lựa chọn
  này; đổi định nghĩa Thể là một đăng ký mới, không làm trong job này.
