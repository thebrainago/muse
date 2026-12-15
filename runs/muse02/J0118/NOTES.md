# J0118 — NOTES

## Đóng băng

- Commit đăng ký (DANG_KY_TRUOC.md): 661ab6458ddb650a9232e33df27c22034ca409c4 — push trước khi tính chỉ số.
- Commit chỉ số (CHI_SO_TRUOC.csv): 959e983ec7d9790067cba6cd0277bebcc407b0b5; sha256 CHI_SO_TRUOC.csv: f618d284b6856185ec0babde75cf8827562f43ff0e01d3c9a4d25415c3133901 — push riêng trước khi gộp kết cục; file không có cột kết cục. CHI_SO_DANG_THE.csv trong commit cuối mang cùng số chỉ số, thêm cột thành phần.
- Kết cục (KET_QUA_THAT.csv) chỉ xuất hiện ở commit cuối. Không sửa chỉ số hay dự đoán sau đối chiếu.

## Quyết định xử lý

- Khử trùng theo (ngày sinh, họ chuẩn hóa): 6 trùng J0107∩J0113 (Diana, Frida Kahlo, Amelia Earhart, J. F. Kennedy, Richard Nixon, Elvis Presley) lấy dữ kiện J0107. Loại trừ: Ludwig van Beethoven (J0085/NV17) — file gốc không có ngày sinh đầy đủ.
- Giờ sinh chỉ dùng khi file gốc ghi giờ kèm căn cứ: J0107 mức (a)/(b) → 16 người; J0108 DC10 Noether 20:00 (Rodden AA) → 1 người. Tổng có giờ 17, ba trụ 95.
- Lá số tính lại bằng lunar_python sect=1 cho toàn mẫu. Ba ca trụ tính lại khác trụ gốc ở ba trụ đầu (MAU_THUAN, dùng trụ tính lại): P014 Indira Gandhi (ngày Bính Dần đối Ất Sửu), P043 Amelia Earhart (ngày Giáp Thân đối Quý Mùi), P071 Bob Marley (năm Giáp Thân đối Ất Dậu). P007 Mao Trạch Đông: file gốc có trụ giờ Giáp Thìn dù giờ ghi không rõ; J0118 luận ba trụ. Sáu ca J0084/J0085 ban đầu bị bộ phân tích chuỗi trụ không dấu đọc nhầm Tý/Tỵ; kiểm tay cho thấy ba trụ đầu khớp — không tính là lệch.
- O_MAT60: CO khi năm mất − năm sinh < 60. P019 Bill Gates còn sống, 70 tuổi năm 2026 → KHONG xác định. MAU_THUAN năm mất: P043 Earhart 1937 (mất tích) đối 1939 (tuyên bố pháp lý); P086 Arbakov 2003 đối 2004; P106 Đinh Văn Thắng 1974 đối 1995 — phía còn lại không đổi O_MAT60 ở cả ba ca.
- O_TAI: 39/112 ca gắn cờ biên giới (di sản phình sau mất, tài sản thừa kế/vốn gốc gia đình, tranh cãi quy thuộc, sát ngưỡng). Độ nhạy loại 39 ca này: H3 54,8% đối nền 76,7% — kết luận không đổi.
- Hoán vị: xáo trộn cặp (R, CHE_THAN), 1000 lần, seed 20261218; phân vị 95% chạy lại cùng seed khớp cả ba giả thuyết (H1 58,9%, H2 60,7%, H3 58,9%).

## Giới hạn đã ghi

- Mức mù ở tầng công thức (một phần kết cục đã biết từ đề trước); chỉ số do script tính từ dữ kiện sinh sau khi công thức đóng băng.
- 95/112 ca ba trụ; kết cục nhị phân; mẫu thiên về người nổi tiếng. Chi tiết ở KIEM_DINH.md mục 7 và KHOANG_TRONG.md.
