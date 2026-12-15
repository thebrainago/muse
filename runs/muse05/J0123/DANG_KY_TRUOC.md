# J0123 — Đăng ký trước (trước khi lập nhận định và đối chiếu)

Ngày đăng ký: 2026-12-16 (Asia/Bangkok). File này push trước NHAN_DINH_TRUOC.csv và trước mọi đối chiếu tiểu sử.

## Mẫu
- Ít nhất 24 người đã mất, ít nổi tiếng hơn mẫu J0113, có ngày sinh công khai kèm URL Wikipedia; ít nhất 10 nữ.
- Loại trừ: toàn bộ người của J0084, J0085, J0098, J0107, J0108, J0113, J0117 (nếu thấy danh sách).
- Ưu tiên có giờ sinh; nếu không có giờ chắc chắn thì lập 3 trụ năm–tháng–ngày theo tiết khí, ghi riêng nhóm không giờ. Không bịa giờ.
- Năm cưới/ly hôn/góa, năm cha/mẹ mất lấy từ trang Wikipedia của nhân vật (và trang cha/mẹ/phối ngẫu khi cần), ghi URL trong SU_KIEN.csv; thiếu dữ kiện thì câu đó không chấm, không suy đoán.

## Mệnh đề
- H1: cưới lần đầu trong cửa sổ tuổi tối đa 8 năm do rubric chỉ ra; nếu rubric không chỉ cửa sổ thì nhận định "không cưới".
- H2: ly hôn/góa/tan vỡ hôn nhân trong cửa sổ tuổi tối đa 8 năm, hoặc "không biến cố hôn nhân lớn".
- L1: cha mất khi mệnh chủ trong cửa sổ tuổi tối đa 15 năm, hoặc "cha còn sống khi mệnh chủ 40 tuổi".
- L2: mẹ mất, cùng cách.
- Hai câu cố định để so: "cưới trước 30 tuổi", "từng ly hôn" (rubric J0113).

## Rubric cơ học (chốt trước)
Quét từng năm tuổi 16–70. Điểm năm cho hôn nhân: lưu niên can là tinh phối ngẫu (nữ Quan Sát, nam Tài) +2; lưu niên chi lục hợp cung ngày +2; lưu niên chi tàng tinh phối ngẫu +1; lưu niên chi xung cung ngày −1 cho cưới, +2 cho tan vỡ; lưu niên can là Tỷ Kiếp +1 cho tan vỡ. Cửa sổ H1 = 8 năm quanh năm điểm cưới cao nhất (nếu điểm tối đa ≥3, ngược lại "không cưới"); H2 tương tự với điểm tan vỡ (≥3).
Cha: cung năm là cung cha, Thiên Tài là tinh cha phụ; năm lưu niên chi xung chi năm +2, can khắc Thiên Tài +1. Mẹ: cung tháng, Chính Ấn; xung chi tháng +2, can khắc Chính Ấn +1. Cửa sổ 15 năm quanh đỉnh điểm tuổi 0–70 nếu điểm ≥2; nếu đỉnh ở tuổi >40 và điểm thấp thì nhận định còn sống ở tuổi 40 theo quy tắc ghi trong code.
Mức mù: người lập biết một số tiểu sử nổi tiếng; giảm thiên lệch bằng rubric cơ học cố định, đăng ký trước bằng commit, không sửa nhận định sau đối chiếu.

## Chấm, nền, hoán vị
- Trúng khi năm sự kiện thật nằm trong cửa sổ, hoặc nhận định phủ định đúng.
- Tỷ lệ nền từng câu = max(p,1−p) trên mẫu chấm được; nền gộp trọng số theo số câu; kèm nền 50%.
- Nền chéo cửa sổ: chấm mệnh đề của người này trên tiểu sử người khác trong mẫu.
- Hoán vị lá số ↔ tiểu sử 1000 lần, seed 20261216; báo trung bình, phân vị 95% (kiểm lại bằng chính seed), p=(số lần ≥ quan sát +1)/1001.
- Vượt nền chỉ khi tỷ lệ trúng > nền gộp và > phân vị 95% hoán vị. Không chọn hậu nghiệm.
