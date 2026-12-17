# ĐĂNG KÝ TRƯỚC — J0157 Human Design v2 engine

Thời điểm tạo: trước khi chạy unit test đối chiếu lá số tham chiếu (chỉ đối chiếu engine, không kiểm luật thống kê).

## Câu hỏi
Engine `humandesign_v2.py` tính lá số Human Design từ thời điểm sinh UTC có khớp lá số tham chiếu công khai (Type, Authority, Profile, cổng Mặt Trời/Trái Đất P và D) và có nghiệm Design đúng sai số < 1 giây cung hay không?

## Định nghĩa đầu vào / đầu ra
- Đầu vào: `dt_utc` (datetime có múi UTC), `node="true"` (mặc định), `design_arc_deg=88.0`.
- Đầu ra `compute_hd_chart`: 13 thiên thể Personality và Design (kinh độ hoàng đạo biểu kiến, nhiệt đới, địa tâm bằng `pyswisseph`), JD Design, sai số nghiệm (giây cung), cổng/hào theo Rave Mandala, 9 trung tâm định nghĩa, kênh định nghĩa, Definition, Type, Authority, Profile, Incarnation Cross (4 cổng + góc).
- Đầu ra `extract_hd_features`: đặc trưng phẳng (Type, Authority, Profile, Definition, 9 trung tâm 0/1, 36 kênh 0/1, 26 cổng kích hoạt, cổng/hào Mặt Trời P và D).

## Đặc trưng (tính được bằng code)
- Personality: lúc sinh; Design: thời điểm trước sinh mà kinh độ Mặt Trời = kinh độ Mặt Trời lúc sinh − 88° (mod 360), giải bằng chia đôi tới sai số < 1 giây cung.
- Rave Mandala: cổng 41 bắt đầu tại 302,0000°; 64 cổng × 5,625°; 6 hào × 0,9375°; thứ tự cổng theo đề.
- Trung tâm định nghĩa khi có ít nhất một kênh đủ hai cổng (P hoặc D). Definition = số thành phần liên thông của các trung tâm định nghĩa qua kênh.
- Type/Authority/Profile theo quy tắc chuẩn ghi trong đề.

## Giả thuyết được phép kiểm (≤ 10)
H1: ≥6 lá số tham chiếu công khai khớp Type/Authority/Profile và cổng Mặt Trời/Trái Đất P/D.
H2: Nghiệm Design đạt |Δ| < 1 giây cung.
H3: Design cách sinh khoảng 86–90 ngày (không cố định 88 ngày).
H4: Biên cổng 41 tại 302,0000° và biên hào đúng theo công thức mandala.
H5: Trái Đất = Mặt Trời + 180° (mod 360) ở cả P và D.
H6: Reflector (không trung tâm định nghĩa) → Authority Lunar.

## Mẫu tham chiếu
≥6 người nổi tiếng có lá số HD công bố kèm nguồn URL và giờ sinh UTC truy được (Astro-Databank/Wikipedia/cơ quan công khai). Không bịa ca/giờ sinh/tọa độ/lá số.

## Nền so sánh & phép kiểm
- Đối chiếu trực tiếp giá trị kỳ vọng công khai vs tính được; sai lệch ghi rõ từng trường.
- Không kiểm luật thống kê, không tính p-value trong job này.

## Tiêu chí đạt
≥15 unit test đạt; ≥6 lá số tham chiếu khớp các trường đã công bố (Type/Authority/Profile/cổng Mặt Trời P/D); nghiệm Design < 1 giây cung. Không đạt trường nào thì ghi đúng số thật, không chọn lọc lại.
