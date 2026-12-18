# Khoảng trống & khuyến nghị (J0170)

- **Khung/nhãn**: cần khung mới chưa lộ nhãn, giờ sinh AA/A + múi giờ đầy
  đủ; mỗi bài toán nhãn (giau_lon, lanh_dao, nghe_thuat, ly_hon) tối thiểu
  50/50 toàn mẫu và, theo power, test có nhãn n≈200 nếu giữ cổng hiện tại
  và kỳ vọng precision thật ~75% với tỷ lệ bắn ~35% (tổng khung có nhãn
  ~400 cho một bài toán, chia train/test 50/50). Luật kênh hiếm (bắn
  ~15%) cần test n≥100 chỉ để kỳ vọng n_fired ≥15 — tránh đăng ký luật
  kênh đơn lẻ trừ khi khung rất lớn.
- **Cổng**: nếu hiệu ứng kỳ vọng chỉ 60–65% precision, phải đăng ký cổng
  khác trước khi thu dữ liệu (vd bỏ ngưỡng precision 70%, giữ Wilson_lo >
  nền + q_BH <0,05 + n_fired tối thiểu + ablation), vì cổng hiện tại có
  power tiến về 0 cho hiệu ứng vừa dù mẫu lớn.
- **Nhãn**: nhãn âm cần đo trực tiếp hơn "không có dấu hiệu giàu lớn";
  cân bằng giới/thời đại giữa hai nhóm nhãn hoặc ghi biến kiểm soát.
- **Engine**: nhánh Authority Sacral/Self-Projected/Mental/Ego mới kiểm
  bằng ca tổng hợp kiểm logic, chưa có lá số tham chiếu công bố đối chiếu;
  tên Incarnation Cross đầy đủ chưa tra bảng; độ nhạy biên hào chưa đo.
- **Bộ luật N01–N10**: giữ nguyên đăng ký cho khung mới nếu kiểm tiếp;
  không sửa theo số exploratory trên test đã lộ của J0158.
