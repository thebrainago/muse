# J0146 — Đăng ký trước (bản local / nguồn công khai)

- Alias ghi trong file: `muse07` (nhãn chuỗi job; không phải claim trên repo nào).
- Thời điểm đăng ký: xem `NOTES.md` (UTC, kèm sha256 của file này và `TIEU_CHI_XEP_LOP.md`).
- Phạm vi: chỉ nguồn công khai hợp pháp (Astro-Databank, Wikipedia, Wikidata, Britannica, danh sách tài sản/trang cơ quan công khai, archive.org public domain). Không truy cập repo, không token/khóa, không clone/commit/push/claim/lịch.
- Đầu ra local: `~/workspace/runs/muse07/J0146/`.

## Câu hỏi chính

Các điều kiện Manh Phái về Tài Khố, chế Quan Sát, chủ/tân vị có phân biệt được lớp
“giàu lớn / doanh nhân thành đạt” với lớp đối chứng “không giàu lớn” ngoài mẫu
(train/test) hay không, ở mức precision ≥ 70% theo tiêu chí mục C của đề?

Kết cục chính: nhị phân `nhan_giau_lon` (1 = giàu lớn/doanh nhân thành đạt,
0 = đối chứng không giàu lớn), xếp lớp theo `TIEU_CHI_XEP_LOP.md`, không dựa lá số.
Kết cục phụ mô tả: `kieu_su_nghiep` (doc_lap / to_chuc_luong / hon_hop), chỉ báo cáo
mô tả, không dùng chọn luật.

## Mẫu mục tiêu

- Mục tiêu n ≥ 80, mỗi lớp ≥ 35, giờ sinh Rodden AA/A.
- Hạng B bị loại khỏi phân tích chính vì đặc trưng phụ thuộc trụ giờ; C/DD/X loại.
- Nếu sau tìm kiếm thật không đủ n ≥ 80 AA/A cân bằng với nhãn khách quan:
  không bịa, không hạ chuẩn lặng lẽ; ghi n đạt được, phân bố Rodden, lý do thiếu,
  `status: partial` trong MANIFEST, vẫn phân tích mẫu đạt được với giới hạn rõ.
- Chỉ nhân vật công khai. Ưu tiên sinh 1800–1990 và kết cục sự nghiệp/tài sản đã chín
  (mất rồi, hoặc đỉnh tài sản/sự nghiệp đã được nguồn công khai ghi).

## Tính trụ và đặc trưng (bằng code)

Tái dùng logic trụ năm/tháng/ngày của code local `~/workspace/out/J0127/code/predict.py`
(tiết khí xấp xỉ cố định, Lập Xuân 4/2, Ngũ Hổ Độn, trụ ngày sexagenary offset 49),
mở rộng trụ giờ bằng Ngũ Thử Độn từ can ngày và giờ đồng hồ địa phương ghi trong nguồn.
Không hiệu chỉnh giờ mặt trời thật, không đổi ngày lúc 23:00 (dùng ngày lịch ghi trong
nguồn); đây là giới hạn ghi rõ trong `KHOANG_TRONG.md`.

Token thập thần: 7 vị trí ngoài can ngày — can/chi năm, can/chi tháng, chi ngày,
can/chi giờ — mỗi vị trí lấy hành chính (can theo hành của can, chi theo hành chính
của chi; không dùng tàng can cho đếm thập thần). Lớp thập thần rút gọn theo hành
so với nhật chủ: Tỷ Kiếp (đồng hành), Thực Thương (nhật chủ sinh), Tài (nhật chủ khắc),
Quan Sát (khắc nhật chủ), Ấn (sinh nhật chủ).

Định nghĩa vận hành:

- `tai_kho_branch`: chi mộ của hành Tài theo nhật chủ — Mộc→Mùi, Hỏa→Tuất,
  Thổ→Thìn, Kim→Sửu, Thủy→Thìn.
- `tai_kho_co`: có chi nào trong tứ trụ bằng `tai_kho_branch`.
- `tai_kho_mo`: có Tài Khố và khố bị mở theo nghĩa vận hành: một chi khác xung khố
  (Thìn–Tuất, Sửu–Mùi), hoặc khố thuộc Sửu/Mùi/Tuất và có thêm một chi khác trong
  bộ Sửu–Mùi–Tuất (hình), hoặc khố Thìn xuất hiện ≥ 2 lần (tự hình).
- `tai_count, quan_count, thuc_thuong_count, ty_kiep_count, an_count`: đếm token
  theo lớp trên 7 vị trí.
- `che_quan_thuc`: Thực Thương ≥ 1 và Quan Sát ≥ 1.
  `che_quan_ty`: Tỷ Kiếp ≥ 1 và Quan Sát ≥ 1. `che_quan_any`: một trong hai.
- `che_sach`: Quan Sát 1–2, có Thực Thương hoặc Tỷ Kiếp, và
  (Thực Thương + Tỷ Kiếp) ≥ Quan Sát.
  `che_khong_sach`: Quan Sát ≥ 3, hoặc Quan Sát ≥ 1 mà Thực Thương + Tỷ Kiếp = 0.
- Chủ vị = chi ngày + can/chi giờ; tân vị = can/chi năm + can/chi tháng.
  `tai_chu_vi`, `tai_tan_vi`, `quan_chu_vi`, `quan_tan_vi`: có token lớp tương ứng
  ở vị tương ứng.
- `tai_ve_chu_hop`: có Tài ở tân vị và (chi tân vị hợp chi chủ vị theo lục hợp
  Tý–Sửu, Dần–Hợi, Mão–Tuất, Thìn–Dậu, Tỵ–Thân, Ngọ–Mùi; hoặc can Tài ở tân vị
  hợp can ngày theo Giáp–Kỷ, Ất–Canh, Bính–Tân, Đinh–Nhâm, Mậu–Quý).
- `duong_tai_chuoi`: Quan Sát ≥ 1, Thực Thương ≥ 1, Tài ≥ 1 (chuỗi đương tài vận hành).
  `duong_tai_ty`: Tỷ Kiếp ≥ 1 và Tài ≥ 1.
- `dang_the`: Tỷ Kiếp + Ấn (điểm đảng thế vận hành); `dang_manh`: đảng thế ≥ 3.
- `tai_thuc`: Tài ở chi tháng (lệnh) hoặc `tai_count ≥ 2`.
  `tai_hu`: `tai_count = 1` và token Tài duy nhất nằm ở can/chi năm.
- `xung_count, hop_count, hai_count, hinh_count`: đếm cặp chi trong tứ trụ theo
  lục xung, lục hợp, lục hại (gộp xuyên/hại), hình (Dần–Tỵ–Thân, Sửu–Mùi–Tuất,
  Tý–Mão, tự hình Thìn/Ngọ/Dậu/Hợi khi lặp).
- `diem_giau`: tổng 6 cờ `tai_kho_mo + tai_chu_vi + che_sach + duong_tai_chuoi
  + tai_thuc + dang_manh` (0–6).

## Ứng viên điều kiện (tối đa 20, liệt kê trước)

- R01 `tai_kho_mo`
- R02 `tai_kho_co`
- R03 `tai_kho_mo & tai_chu_vi`
- R04 `tai_kho_mo & che_sach`
- R05 `che_sach`
- R06 `che_quan_thuc`
- R07 `che_quan_ty`
- R08 `tai_chu_vi & quan_chu_vi`
- R09 `tai_chu_vi & che_sach`
- R10 `tai_ve_chu_hop`
- R11 `duong_tai_chuoi`
- R12 `tai_thuc & dang_manh`
- R13 `tai_count >= 2`
- R14 `tai_chu_vi & tai_thuc`
- R15 `diem_giau >= 4`
- R16 `diem_giau >= 3`
- R17 `diem_giau >= 5`
- R18 `tai_kho_mo & tai_ve_chu_hop & che_sach`
- R19 `quan_chu_vi & che_quan_any`
- R20 `tai_count >= 1 & tai_hu = 0 & che_sach`

Không dò thêm điều kiện ngoài 20 luật trên. Số luật đã thử = 20.

## Chia mẫu, khóa luật, chấm test

- Seed: `J0146-20261217`.
- `split = train` nếu `int(sha256("<seed>|<id_ca>"), 16) % 2 == 0`, ngược lại `test`.
  Luật này áp dụng như nhau trong từng lớp (phân tầng theo kỳ vọng); báo cáo số thật
  train/test theo lớp, không chỉnh tay sau khi thấy kết quả.
- Chọn luật chỉ trên train: trong các luật có số ca train bắn ≥ 5, chọn precision
  train cao nhất; hòa thì coverage train cao hơn; hòa nữa thì số hiệu luật nhỏ hơn.
  Nếu không luật nào bắn ≥ 5 trên train, hạ ngưỡng bắn train xuống ≥ 1 và ghi rõ.
- Viết `LUAT_KHOA.md` + `DU_DOAN_TEST.csv`, ghi sha256 của chúng vào `NOTES.md`
  trước khi chấm test. Chấm test một lần, không sửa luật sau khi thấy test.
- Báo cáo cho luật khóa và từng luật trên test (mô tả): n, fired, precision,
  coverage, Wilson 95% cho precision, nền lớp đa số của test, p hoán vị, đường cong
  precision–coverage theo ngưỡng `diem_giau >= k` (k = 0..6) trên test.
- Hoán vị: 2000 lần, seed cố định 1462026; mỗi lần xáo nhãn toàn mẫu giữ nguyên
  tổng số lớp, lặp lại toàn bộ quy trình chọn luật trên train rồi tính precision
  của luật được chọn trên test (fired = 0 thì precision hoán vị = 0).
  p = (1 + số lần precision hoán vị ≥ precision quan sát) / 2001.
- Đạt ≥ 70% chỉ khi trên test: precision ≥ 70%, cận dưới Wilson 95% > nền test,
  p < 0,05, và coverage ≥ 20% hoặc ≥ 10 ca test bắn, lấy điều kiện lớn hơn
  (tức fired ≥ max(ceil(0,20 × n_test), 10) khi diễn giải chặt; báo cáo cả hai số).
- So sánh phụ: nền lớp đa số và các luật một đặc trưng đơn (R02, R05, R13) trên test.

## Trung thực

Không bịa ca/giờ sinh/URL/nhãn, không chọn lọc ca/luật/ngưỡng sau khi thấy kết quả
để giả 70%. Không lặp phép kiểm U2/G1. Mọi tỷ lệ tính lại bằng code trong `code/`.
