# J0124 — Đăng ký trước đảng thế đại vận

Ngày đăng ký: 2026-12-16 (Asia/Bangkok). Push trước NHAN_DINH_TRUOC.csv và đối chiếu.

## Mẫu
Dùng lại 24 người của J0123 (14 nữ, 10 nam, đã mất, 3 trụ không giờ), sự kiện hôn nhân/lục thân và tuổi mất từ SU_KIEN.csv của J0123, URL Wikipedia trong NHAN_VAT.csv. Loại trừ như J0123.

## Đại vận (quy ước chốt trước)
Không giờ sinh nên tuổi khởi vận quy ước 5 tuổi cho mọi người (ghi là giới hạn). Chuỗi đại vận từ trụ tháng: dương nam/âm nữ đi thuận, âm nam/dương nữ đi nghịch trong vòng 60 can chi. Mỗi vận 10 năm: 5–14, 15–24, … chỉ lấy vận bắt đầu không muộn hơn tuổi mất.

## Chỉ số đảng thế đại vận (công thức chốt trước)
Thể = nhật chủ, Ấn, Tỷ Kiếp. Dụng = Tài, Quan Sát. Thực Thương trung tính (0).
- Lực nguyên cục = (số chữ Thể trong 3 can + tàng can 3 chi) − (số chữ Dụng tương tự).
- Cộng đại vận: can vận Thể +2, Dụng −2; mỗi tàng can chi vận Thể +1, Dụng −1.
- Chi vận lục hợp cung ngày +1; xung cung ngày −1; xung cung tháng −1; hợp cung tháng +1.
- Chỉ số = lực nguyên cục/3 + điểm đại vận. Dự đoán "thuận" khi chỉ số ≥ 0, "nghịch" khi < 0.
Bổ thần/tặc thần: phía Thể đông là đảng thế chính; vận thêm Thể là bổ, vận thêm Dụng là tặc theo công thức trên (đơn giản hóa ghi rõ, chưa xét chế hóa đầy đủ của J0009).

## Nhãn thật (quy tắc chốt trước)
Đại vận "nghịch" nếu trong khoảng tuổi vận có ít nhất một: cha/mẹ/phối ngẫu mất, ly hôn/tan vỡ hôn nhân, bản thân mất. Ngược lại "thuận". Sự kiện lấy từ J0123 SU_KIEN.csv; tuổi mất từ Wikipedia.

## Nền và hoán vị
Nền = max(p,1−p) tỷ lệ vận thuận thật; kèm 50%. Hoán vị nhãn dự đoán giữa các vận 1000 lần seed 20261216, báo trung bình, phân vị 95%, p=(số lần ≥ quan sát +1)/1001. So trong cùng người: tỷ lệ cặp vận cùng người mà chỉ số cao hơn trùng nhãn thuận hơn. Vượt nền chỉ khi trúng > nền và > phân vị 95%. Không chọn hậu nghiệm ngưỡng.
Mức mù: mẫu và sự kiện đã biết từ J0123; công thức và ngưỡng chốt bằng commit đăng ký trước khi tính nhãn.
