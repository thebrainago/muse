# DANG_KY_TRUOC J0145 — muse05, 2026-12-17

Commit và push riêng file này trước khi tra bất kỳ kết cục nào. Mã commit + sha256 ghi ở NOTES.md.

## Câu hỏi chính

Thang lực Chế/Hợp/Xung định lượng v1 (code/thang_luc.py) có nâng độ chính xác ngoài mẫu (test giữ kín) so với đặc trưng nhị phân "có chế/hợp/xung" và so với nền, cho kết cục chết tai nạn/bạo lực, hay không.

## Mẫu và chia mẫu

- Mẫu: 100 người đầu khung KHUNG_MAU.csv của J0142 (UV001–UV100, Astro-Databank AA/A, dữ kiện sinh + URL trong MAU.csv). Khung đã loại các mẫu J0086/J0109/J0111/J0121/J0136.
- Chia 50/50: split = "train" nếu int(sha256("J0145-20261217|<ma_ca>"),16) % 2 == 0, ngược lại "test". Seed: `J0145-20261217`.
- Ca không tra được nguyên nhân chết: loại khỏi chấm, báo số lượng; không thay ca.

## Kết cục nhị phân duy nhất

Chết tai nạn/bạo lực = 1 khi Wikidata P509 (cause of death) hoặc P1196 (manner of death) có nhãn chứa một trong: accident, homicide, suicide, execution, assassination, murder, drowning, traffic, fall, gunshot, stab, poison, explosion, war, killed. Có nguyên nhân/cách chết khác (bệnh, tự nhiên) = 0. Không có dữ kiện = thiếu, loại khỏi chấm. Bệnh cấp không tách riêng được bằng nguồn này, ghi ở KHOANG_TRONG.md.

## Đặc trưng lá số (code/thang_luc.py)

Tứ trụ bằng sxtwl (năm theo Lập Xuân, tháng theo tiết, giờ theo nhật can; sinh 23 giờ giữ nguyên ngày, ghi giới hạn). Mỗi quan hệ Chế (can khắc can), Hợp (can hợp, chi lục hợp), Xung (chi lục xung) giữa các trụ được chấm: nền 2; khoảng cách trụ liền kề +2, cách một trụ +1, xa nhất 0; can có căn (hành xuất hiện ở chi chính/tàng can) +1; được lệnh tháng (đồng hành hoặc được tháng sinh) +1, bị tháng khắc -1; chạm chủ vị ngày/giờ +1; số chữ cùng đảng hỗ trợ tối đa +2; bị quan hệ khác giải (cùng chữ tham gia hợp/xung khác) -1. Tổng theo loại: luc_che, luc_hop, luc_xung; che_sach = quan hệ chế mạnh nhất trừ số quan hệ hợp chạm vào hai chữ của nó. Đặc trưng nhị phân đối chứng: co_che, co_hop, co_xung.

## Quy tắc ứng viên được phép thử trên train

Với mỗi điểm S trong {luc_xung, luc_che, luc_hop, che_sach, luc_xung-luc_che} và mỗi ngưỡng nguyên trong khoảng giá trị train, hai hướng S >= ngưỡng và S <= ngưỡng, dự đoán kết cục 1 khi thỏa, còn lại không dự đoán (luật bắn chọn lọc). Cộng ba luật nhị phân co_xung/co_che/co_hop bắn khi = 1. Chọn luật train tốt nhất theo: precision cao nhất, hòa thì coverage cao hơn, hòa nữa thì ít ngưỡng cực đoan hơn; chỉ xét luật bắn ít nhất 5 ca train. Số luật đã thử báo trong TY_LE.md.

## Khóa luật và chấm test

LUAT_KHOA.md + DU_DOAN_TEST.csv commit/push riêng trước khi tính kết cục test. Chấm test một lần: n, fired, precision, coverage, Wilson 95%, nền đa số test, p hoán vị xáo kết cục test 10.000 lần seed 20261217 cho luật đã khóa; p train lặp lại toàn bộ chọn luật mỗi lần hoán vị 1.000 lần.

## Tiêu chí đạt

Đạt ≥ 70% chỉ khi test: precision ≥ 70%, cận dưới Wilson 95% > nền, p < 0,05, coverage ≥ 20% hoặc ≥ 10 ca test bắn (lấy lớn hơn). Không đạt thì ghi số thật, không sửa luật sau test.

## Nguồn và giới hạn đăng ký

Repo huyen-hoc không truy cập được bằng token hiện tại (403 khi clone ngày 2026-12-17); phân xử 12 mâu thuẫn dùng runs Manh Phái trong repo muse và ghi khoảng trống. Không lặp phép kiểm U2. Chỉ người công khai đã mất.
