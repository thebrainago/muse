# J0118 — KIỂM ĐỊNH CHỈ SỐ ĐẢNG THẾ

Công thức, ngưỡng, giả thuyết và tiêu chí chốt trong DANG_KY_TRUOC.md trước khi tính chỉ số. Chỉ số đóng băng ở CHI_SO_TRUOC.csv (commit 959e983ec7d9790067cba6cd0277bebcc407b0b5, sha256 f618d284b6856185ec0babde75cf8827562f43ff0e01d3c9a4d25415c3133901). Kết cục gộp sau đó từ KET_QUA_THAT.csv. Mọi số trong file này khớp CHI_SO_DANG_THE.csv và KET_QUA_THAT.csv, tính bằng script (scripts/dang_the.py cho chỉ số; thống kê hoán vị seed 20261218, 1000 lần, phân vị 95% kiểm tra bằng chạy lại cùng seed — khớp).

## 1. Mẫu

- Nguồn: J0084 (15), J0085 (17), J0107 (24), J0113 (24), nhóm đối chứng J0108 (12), J0117 (27) = 119 lượt người.
- Khử trùng: 6 người trùng J0107 ∩ J0113 (Diana, Frida Kahlo, Amelia Earhart, J. F. Kennedy, Richard Nixon, Elvis Presley) tính một lần theo dữ kiện J0107. Loại trừ 1: Ludwig van Beethoven (J0085) — file gốc không có ngày sinh đầy đủ (chỉ ngày rửa tội). Mẫu cuối: **112 người** (nữ 44, nam 68; có giờ sinh 17, ba trụ 95).
- Lá số tính lại thống nhất bằng lunar_python (sect=1, tiết khí). Ba ca trụ tính lại khác trụ gốc ở ba trụ năm/tháng/ngày, ghi MAU_THUAN và dùng trụ tính lại theo đăng ký: P014 Indira Gandhi (trụ ngày Bính Dần ở J0084 — file gốc dùng giờ 23h theo sect=1 nhưng cột giờ ghi không rõ — đối phía Ất Sửu tính lại lúc 12:00); P043 Amelia Earhart (trụ ngày Giáp Thân ở J0107 đối phía Quý Mùi tính lại); P071 Bob Marley (trụ năm Giáp Thân ở J0113 theo năm âm lịch đối phía Ất Dậu theo tiết khí). P007 Mao Trạch Đông: file gốc có trụ giờ Giáp Thìn dù cột giờ ghi không rõ; ba trụ đầu khớp, J0118 luận ba trụ.

## 2. Phân phối chỉ số

- R = DUNG/(THE+DUNG): nhỏ nhất 0,147, trung vị 0,512, lớn nhất 0,891. Đảng thế dụng mạnh (R ≥ 0,55): 50 người; cân bằng (0,45 < R < 0,55): 23; thể mạnh (R ≤ 0,45): 39.
- CHE_THAN = 1: 45 người.
- R trung bình theo kết cục: O_QUYEN CO 0,551 đối KHONG 0,514; O_TAI CO 0,502 đối KHONG 0,529; O_MAT60 CO 0,498 đối KHONG 0,534. Ba chênh lệch đều nhỏ, hai trong ba ngược chiều giả thuyết.

## 3. Ba giả thuyết đăng ký trước

Tiêu chí đạt cho từng giả thuyết: tỷ lệ đúng > tỷ lệ nền max(p, 1−p) VÀ p hoán vị < 0,05, mẫu chấm được ≥ 80.

### H1 — R ≥ 0,55 → O_QUYEN (lãnh đạo tối cao cấp quốc gia)

- Kết cục thật: CO 22/112 (p = 19,6%); nền = 80,4%.
- Dự đoán đúng 62/112 = **55,4%** — dưới nền 25,0 điểm.
- Ma trận: TP 11, FP 39, FN 11, TN 51. Độ nhạy 50,0%; độ đặc hiệu 56,7%; giá trị dự đoán dương 22,0% (gần như bằng tỷ lệ CO gốc 19,6%: gắn cờ R ≥ 0,55 gần như không làm tăng xác suất cầm quyền).
- Hoán vị: trung bình 53,4%, phân vị 95% 58,9%, p = 0,3956. AUC của R: 0,564.
- Kết luận H1: **không đạt** (dưới nền và không vượt hoán vị).

### H2 — CHE_THAN = 1 → O_MAT60 (mất trước 60)

- Kết cục thật: CO 39/112 (p = 34,8%); nền = 65,2%. (Bill Gates còn sống, 70 tuổi năm 2026: O_MAT60 = KHONG xác định.)
- Dự đoán đúng 58/112 = **51,8%** — dưới nền 13,4 điểm, xấp xỉ mức hoán vị trung bình.
- Ma trận: TP 15, FP 30, FN 24, TN 43. Độ nhạy 38,5%; độ đặc hiệu 58,9%; giá trị dự đoán dương 33,3% (bằng tỷ lệ gốc 34,8%).
- Hoán vị: trung bình 52,8%, phân vị 95% 60,7%, p = 0,6673. AUC của (điểm quan sát − điểm ấn): 0,434 (dưới 0,5: chiều liên hệ ngược giả thuyết).
- Kết luận H2: **không đạt**.

### H3 — R ≥ 0,55 → O_TAI (tài lớn)

- Kết cục thật: CO 32/112 (p = 28,6%); nền = 71,4%.
- Dự đoán đúng 60/112 = **53,6%** — dưới nền 17,9 điểm.
- Ma trận: TP 15, FP 35, FN 17, TN 45. Độ nhạy 46,9%; độ đặc hiệu 56,2%; giá trị dự đoán dương 30,0% (tỷ lệ gốc 28,6%).
- Hoán vị: trung bình 52,3%, phân vị 95% 58,9%, p = 0,4625. AUC của R: 0,463 (dưới 0,5).
- Kết luận H3: **không đạt**.

### Tiêu chí chung

0/3 giả thuyết đạt. Theo đăng ký: **chỉ số đảng thế theo công thức đã chốt không mang thông tin hơn nền** cho ba kết cục này trên mẫu 112 người.

## 4. Tách nhóm mô tả (không đổi tiêu chí)

- Có giờ sinh (17 người): H1 58,8%, H2 41,2%, H3 58,8%. Ba trụ (95 người): H1 54,7%, H2 53,7%, H3 52,6%. Nhóm có giờ không khá hơn một cách có ý nghĩa; n nhỏ.
- Nữ (44): H1 50,0%, H2 54,5%, H3 43,2%. Nam (68): H1 58,8%, H2 50,0%, H3 60,3%.
- Theo bộ ca gốc: J0084 (15) H1 53,3% / H2 53,3% / H3 60,0%; J0085 (16) 68,8% / 50,0% / 56,2%; J0107 (24) 54,2% / 50,0% / 45,8%; J0113 (18) 50,0% / 50,0% / 55,6%; đối chứng J0108 (12) 58,3% / 58,3% / 58,3%; J0117 (27) 51,9% / 51,9% / 51,9%. Không bộ ca nào vượt nền của chính nó ở cả ba giả thuyết; J0117 — bộ ca ít nổi tiếng nhất — cho kết quả đúng bằng mức ngẫu nhiên ở cả ba.

## 5. Độ nhạy đăng ký trước

- Ngưỡng R 0,50: H1 50,0%, H3 48,2%. Ngưỡng R 0,60: H1 60,7%, H3 57,1%. Cả hai vẫn dưới nền (80,4% và 71,4%).
- Công thức không điều chỉnh hợp/xung: H1 58,0%, H3 54,5% — không đổi kết luận.
- Loại 39 ca biên giới O_TAI: H3 40/73 = 54,8% đối nền 76,7% của mẫu con — không đổi kết luận.
- Phía còn lại của MAU_THUAN năm mất (P043 Earhart 1939 thay 1937; P086 Arbakov 2004 thay 2003; P106 Đinh Văn Thắng 1995 thay 1974): không ca nào đổi phía O_MAT60.

## 6. Diễn giải

- Điều bị bác bỏ là công thức cụ thể này (trọng số can/tàng can, hệ số lệnh và chủ/tân phẳng, hợp/xung cộng trừ cố định, ngưỡng 0,55, cờ chế thân ba điều kiện) như một máy dự đoán ba kết cục nhị phân trên nguyên cục tĩnh. Kết quả không chứng minh mọi cách định lượng đảng thế đều vô ích, nhưng gánh nặng chứng minh chuyển sang bất kỳ công thức thay thế nào: nó phải được đăng ký trước và thắng nền trên mẫu mới, không phải chỉnh ngưỡng trên chính mẫu này.
- Ba cơ chế thất bại thấy rõ trong BANG_BIEN_THE.md: (i) R gộp tài, quan sát, thực thương thành một phe nên mất phân biệt quan mệnh/tài mệnh — người thể mạnh vẫn có quan/tài mệnh (Lincoln, Jobs, Hawking) và người dụng mạnh chiếm đa số là đỉnh nghề chứ không cầm quyền; (ii) chế thân tĩnh không kéo theo yểu thọ — quan sát có căn và ấn yếu gặp ở cả người mất sớm lẫn người thọ trên 90; (iii) nguyên cục tĩnh không chứa bối cảnh lịch sử và vận — cùng R ≈ 0,75 cho cả Tôn Trung Sơn (cầm quyền) lẫn Phan Bội Châu (không cầm quyền).
- AUC 0,564 của R cho O_QUYEN là tín hiệu yếu nhất quán với nhiễu: p hoán vị 0,40. Không dùng AUC để cứu giả thuyết theo đăng ký.
- Liên hệ G4: thang lực K1 vẫn chưa có. J0118 đóng góp một công thức tính lại được và một kết quả âm sạch: thang lực tương lai cần lượng công phân tầng (căn sâu/nông, mộ khố, chủ/tân theo vị trí làm công), đảng thế biến thiên theo đại vận thay vì nguyên cục tĩnh, và kết cục phân cấp thay vì nhị phân — mỗi thay đổi là một đăng ký mới.

## 7. Giới hạn

- 95/112 ca là ba trụ: chỉ số thiếu trụ giờ ở 85% mẫu.
- Kết cục nhị phân thô; O_TAI có 39/112 ca biên giới (độ nhạy loại ca biên giới không đổi kết luận).
- Mẫu thiên về người nổi tiếng; tỷ lệ CO của O_QUYEN do cấu trúc mẫu (J0084 toàn lãnh đạo, nhóm đối chứng/J0117 toàn học giả) — nền max(p,1−p) đã tính điều này, và hoán vị giữ nguyên cấu trúc mẫu.
- Mức mù ở tầng công thức: một phần kết cục đã biết từ đề trước; chỉ số do script tính từ dữ kiện sinh sau khi công thức đóng băng.
