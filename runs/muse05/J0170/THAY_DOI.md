# Thay đổi v2 → hd_v2_fixed (J0170)

1. **Sửa lỗi thật duy nhất**: `profile_angle()` — Juxtaposition chỉ 4/1;
   Left Angle: 4/6, 5/1, 5/2, 6/2, 6/3; Right Angle: 1/3, 1/4, 2/4, 2/5,
   3/5, 3/6. Bản v2 xếp nhầm 5/1, 5/2, 6/2 (Juxtaposition) và 3/6
   (Left Angle). Trên khung 181 lá: 64 lá đổi góc, 0 lá đổi đặc trưng.
2. **Tách hàm thuần** `classify_centers(defined, components)` và
   `profile_angle(profile)` từ thân `compute_hd_chart()` để kiểm mọi nhánh
   Authority bằng ca tổng hợp; logic Type/Authority giữ nguyên từng dòng.
3. Không đổi: thiên văn (pyswisseph, Design 88° chia đôi), mandala, 36 kênh,
   9 trung tâm, Type, Authority, Profile, Definition,
   `extract_hd_features()`, xử lý múi giờ. Không sửa theo hướng làm thống
   kê đẹp hơn — bằng chứng: đặc trưng 181/181 lá giống hệt v2.
