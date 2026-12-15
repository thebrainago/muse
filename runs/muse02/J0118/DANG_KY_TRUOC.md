# J0118 — ĐĂNG KÝ TRƯỚC (tỷ lệ nền định lượng cho đảng thế, bổ sung G4)

- Đề: J0118, muse02. Môn: Manh Phái (Bát Tự). Cổng: G4 (thang lực định lượng K1 cho đảng thế).
- Thời điểm đăng ký: 2026-12-16 (Asia/Bangkok), trước khi tính bất kỳ chỉ số nào và trước khi gộp kết cục.
- Cam kết: công thức chỉ số, ngưỡng, giả thuyết, định nghĩa kết cục, cách chấm, tỷ lệ nền, phép hoán vị và tiêu chí vượt nền dưới đây chốt tại thời điểm đăng ký. Không đổi ngưỡng hay giả thuyết sau khi xem kết quả. Phân tích ngoài đăng ký, nếu có, ghi rõ là hậu nghiệm.

## 1. Câu hỏi nghiên cứu

J0009 đã tổng hợp đảng thế và bổ thần/tặc thần ở mức định tính (QUY_TRINH_LUAN bước 4–6: vẽ phe lực lượng, lượng công theo căn/chủ-tân/mộ khố/phần thừa, thể/dụng), nhưng thang lực định lượng cho chế/hợp/xung và đảng thế (K1) chưa có. J0118 lập một chỉ số đảng thế bằng số theo đúng các yếu tố J0009 nêu (vị trí can/chi, thông căn, mùa lệnh, hợp xung, chủ/tân), chốt công thức trước, rồi kiểm tra chỉ số có liên hệ với kết cục đời thật hơn mức nền hay không trên toàn bộ ca thật đã nộp.

## 2. Mẫu

### 2.1. Nguồn mẫu
Toàn bộ nhân vật trong các bộ ca đã nộp: J0084 (15 người), J0085 (17 người), J0107 (24 người), J0113 (24 người), nhóm đối chứng J0108 trong DOI_CHUNG.csv (12 người), và J0117 (27 người, bộ ca vừa nộp trong cùng chuỗi đêm 2). Tổng danh nghĩa 119 lượt người.

### 2.2. Khử trùng và loại trừ
- Khử trùng theo người (cùng tên và cùng ngày sinh): người xuất hiện ở hai bộ ca chỉ tính một lần, lấy dữ kiện sinh từ bộ ca sớm hơn theo thứ tự J0084 → J0085 → J0107 → J0113 → J0108 → J0117. Các trùng đã biết: Diana, Frida Kahlo, Amelia Earhart, J. F. Kennedy, Richard Nixon, Elvis Presley (J0107 ∩ J0113).
- Loại trừ: người không có ngày sinh dương lịch đầy đủ (ngày/tháng/năm) trong file NHAN_VAT của bộ ca gốc; ghi danh sách loại trừ kèm lý do.
- Mục tiêu mẫu sau khử trùng: ≥ 80 người. Nếu một kết cục có < 80 ca chấm được, giả thuyết tương ứng ghi "không đủ mẫu".

### 2.3. Lập lá số thống nhất
- Lá số tính lại bằng script từ ngày/giờ sinh trong file gốc: lunar_python, sect=1 (ngày đổi lúc 23:00), năm/tháng theo tiết khí. Giờ sinh chỉ dùng khi file gốc ghi giờ kèm căn cứ mức (a)/(b); còn lại luận 3 trụ.
- Nếu trụ tính lại khác trụ ghi trong file gốc, ghi MAU_THUAN trong KET_QUA_THAT.csv và dùng trụ tính lại cho chỉ số (thống nhất một cách tính); số ca lệch báo trong KIEM_DINH.md.
- Chỉ số tính hoàn toàn từ lá số bằng script (scripts/dang_the.py nộp kèm), không có phán đoán tay từng ca.

## 3. Công thức chỉ số đảng thế (chốt trước)

### 3.1. Điểm hành cơ bản
Ngũ hành: Mộc, Hỏa, Thổ, Kim, Thủy. Can: Giáp/Ất Mộc, Bính/Đinh Hỏa, Mậu/Kỷ Thổ, Canh/Tân Kim, Nhâm/Quý Thủy.

Tàng can theo chi (bản khí / trung khí / dư khí):
- Tý: Quý. Sửu: Kỷ, Quý, Tân. Dần: Giáp, Bính, Mậu. Mão: Ất. Thìn: Mậu, Ất, Quý. Tỵ: Bính, Canh, Mậu.
- Ngọ: Đinh, Kỷ. Mùi: Kỷ, Đinh, Ất. Thân: Canh, Nhâm, Mậu. Dậu: Tân. Tuất: Mậu, Tân, Đinh. Hợi: Nhâm, Giáp.

Trọng số:
- Can thấu: 1,0. Can có căn (hành của can xuất hiện trong tàng can của bất kỳ chi nào trong lá số): ×1,2.
- Tàng can: bản khí 1,0; trung khí 0,5; dư khí 0,3.
- Mùa lệnh: tàng can của chi tháng ×1,5.
- Chủ/tân vị: can và tàng can thuộc trụ ngày và trụ giờ (chủ vị) ×1,15; trụ năm và trụ tháng (tân vị) ×1,0. Hệ số lệnh tháng nhân chồng với hệ số tân vị của trụ tháng.

Điểm hành cơ bản của một hành = tổng trọng số mọi can và tàng can thuộc hành đó sau các hệ số trên.

### 3.2. Điều chỉnh hợp/xung
- Tam hợp đủ ba chi (Thân–Tý–Thìn Thủy; Hợi–Mão–Mùi Mộc; Dần–Ngọ–Tuất Hỏa; Tỵ–Dậu–Sửu Kim): +1,5 cho hành hợp.
- Bán hợp (chi đế vượng Tý/Mão/Ngọ/Dậu cùng một chi khác trong bộ tam hợp): +0,75 cho hành hợp. Củng hợp (hai chi còn lại không có đế vượng): +0,4.
- Tam hội đủ ba chi (Dần–Mão–Thìn Mộc; Tỵ–Ngọ–Mùi Hỏa; Thân–Dậu–Tuất Kim; Hợi–Tý–Sửu Thủy): +1,5. Hội hai chi kề trong bộ: +0,5.
- Lục hợp: Tý–Sửu +0,5 Thổ; Dần–Hợi +0,5 Mộc; Mão–Tuất +0,5 Hỏa; Thìn–Dậu +0,5 Kim; Tỵ–Thân +0,5 Thủy; Ngọ–Mùi +0,5 Hỏa.
- Xung (Tý–Ngọ, Sửu–Mùi, Dần–Thân, Mão–Dậu, Thìn–Tuất, Tỵ–Hợi): −0,5 cho hành của mỗi chi trong cặp xung.
- Điểm hành cuối = điểm cơ bản + điều chỉnh hợp − điều chỉnh xung; sàn 0 cho từng hành.
- Hình, hại, xuyên không vào công thức chính; ghi nhận số cặp hình/hại trong bảng chỉ số để mô tả, và chạy độ nhạy không điều chỉnh hợp/xung ở mục 6.

### 3.3. Phe thể/dụng và chỉ số
Theo J0009 bước 6 và đề J0118:
- Thể = nhật chủ + ấn + lộc + tỷ kiếp. Điểm thể THE = điểm hành của nhật chủ (gồm can nhật chủ và mọi tỷ kiếp cùng hành) + điểm hành ấn (hành sinh nhật chủ) + lộc: +1,0 nếu chi lộc của nhật chủ hiện diện trong lá số (Giáp–Dần, Ất–Mão, Bính–Tỵ, Đinh–Ngọ, Mậu–Tỵ, Kỷ–Ngọ, Canh–Thân, Tân–Dậu, Nhâm–Hợi, Quý–Tý), ngược lại 0.
- Dụng = tài + quan sát + thực thương. Điểm dụng DUNG = điểm hành tài (hành nhật chủ khắc) + điểm hành quan sát (hành khắc nhật chủ) + điểm hành thực thương (hành nhật chủ sinh).
- Chỉ số đảng thế chính: R = DUNG / (THE + DUNG). R ≥ 0,55 gọi là đảng thế dụng mạnh; R ≤ 0,45 đảng thế thể mạnh; khoảng giữa là cân bằng.
- Cờ thể bị chế CHE_THAN = 1 khi đồng thời: quan sát có căn (hành quan sát xuất hiện trong tàng can của ít nhất một chi), điểm quan sát ≥ 2,0, và điểm quan sát > điểm ấn. Ngược lại 0.
- Ghi kèm cho mỗi ca: điểm năm hành, THE, DUNG, R, điểm quan sát, điểm ấn, cờ lộc, CHE_THAN, số cặp hợp/xung đã điều chỉnh.

### 3.4. Tính lại được
Script scripts/dang_the.py nhận ngày/giờ sinh và giới, xuất toàn bộ điểm thành phần; người khác chạy lại phải ra cùng số. Mọi hằng số nằm trong mục 3 này, không có hằng số ẩn.

## 4. Giả thuyết đăng ký trước (tối đa 3)

- H1 (quan mệnh): đảng thế dụng mạnh (R ≥ 0,55) liên hệ với vị thế quyền lực đỉnh cấp quốc gia. Dự đoán: CO khi R ≥ 0,55, KHONG khi R < 0,55. Kết cục O_QUYEN ở 5.2.
- H2 (thể bị chế): thể bị phe dụng chế (CHE_THAN = 1) liên hệ với mất trước 60 tuổi. Dự đoán: CO khi CHE_THAN = 1, KHONG khi CHE_THAN = 0. Kết cục O_MAT60 ở 5.1.
- H3 (tài mệnh): đảng thế dụng mạnh (R ≥ 0,55) liên hệ với tài lớn. Dự đoán: CO khi R ≥ 0,55, KHONG khi R < 0,55. Kết cục O_TAI ở 5.3.

Không thêm giả thuyết thứ tư. AUC của R theo từng kết cục báo kèm như mô tả liên tục, không thay tiêu chí chính.

## 5. Định nghĩa kết cục

- 5.1. O_MAT60: CO khi năm mất − năm sinh < 60. Năm mất lấy từ nguồn công khai thẩm quyền cao nhất; tranh cãi năm mất ghi MAU_THUAN cả hai phía, chấm theo phía được nhiều nguồn độc lập xác nhận hơn, kèm độ nhạy phía còn lại.
- 5.2. O_QUYEN: CO khi từng giữ lãnh đạo tối cao cấp quốc gia: nguyên thủ quốc gia (vua, tổng thống, chủ tịch nước), thủ tướng hoặc tương đương đứng đầu chính phủ, tổng bí thư đảng cầm quyền, hoặc tư lệnh tối cao quân đội quốc gia. Bộ trưởng, nghị sĩ, lãnh đạo tổ chức phi quốc gia, đỉnh nghề chuyên môn không tính CO. Căn cứ chức vụ kèm URL.
- 5.3. O_TAI: CO khi có bằng chứng công khai về tài sản lớn: tỷ phú; sáng lập hoặc sở hữu doanh nghiệp/tập đoàn lớn; tài sản hoặc di sản được ghi nhận ở mức hàng chục triệu USD trở lên (quy đổi tương đương thời đại); hoặc được xếp vào nhóm giàu nhất thời đại/ngành theo nguồn. Thu nhập nghề cao đơn thuần, danh tiếng không kèm tài sản, tài sản của gia đình hoàng gia không do cá nhân tích lũy: KHONG. Ca biên giới (ví dụ di sản lớn lên sau khi mất, khoản dàn xếp ly hôn lớn) gắn cờ biên giới và chạy độ nhạy loại ca biên giới.
- 5.4. Kết cục không xác định được sau tra cứu hai nguồn độc lập: KHONG_KIEM_DUOC, loại khỏi mẫu số của giả thuyết tương ứng, báo số lượng.

## 6. Chấm, tỷ lệ nền, hoán vị, tiêu chí

- Tỷ lệ đúng của một giả thuyết = số dự đoán khớp kết cục / số ca chấm được của kết cục đó.
- Tỷ lệ nền = max(p, 1−p) trên mẫu chấm được (p = tỷ lệ CO thật); ghi kèm nền 50%.
- Hoán vị: xáo trộn cặp (R, CHE_THAN) giữa các người 1000 lần, seed 20261218; mỗi lần tính lại tỷ lệ đúng của ba giả thuyết với cùng ngưỡng; báo trung bình, phân vị 95% và p = (số lần hoán vị ≥ quan sát + 1)/1001 cho từng giả thuyết. Kiểm tra lại phân vị 95% bằng chạy lại đúng seed; hai lần phải khớp.
- AUC: tính AUC của R (liên tục) cho O_QUYEN và O_TAI, và của điểm quan sát trừ điểm ấn cho O_MAT60; AUC chỉ mô tả.
- Tiêu chí từng giả thuyết: đạt khi tỷ lệ đúng > tỷ lệ nền VÀ p hoán vị < 0,05.
- Tiêu chí chung: ≥2/3 giả thuyết đạt → "chỉ số đảng thế mang thông tin hơn nền"; 1/3 đạt → "một phần"; 0/3 đạt → "không vượt nền". Giả thuyết có mẫu chấm được <80 ghi "không đủ mẫu" và không tính vào tử số đạt.
- Tách nhóm mô tả: người có giờ sinh (4 trụ) và người 3 trụ; theo bộ ca gốc; theo giới. Nhóm phụ không đổi tiêu chí.
- Độ nhạy đăng ký trước: (i) ngưỡng R 0,50 và 0,60 cho H1/H3; (ii) công thức không điều chỉnh hợp/xung; (iii) loại ca biên giới O_TAI; (iv) phía còn lại của MAU_THUAN năm mất cho O_MAT60. Độ nhạy chỉ báo cáo.

## 7. Trình tự đóng băng và mức mù

1. DANG_KY_TRUOC.md (file này) commit và push trước khi tính chỉ số; mã commit ghi vào NOTES.md.
2. Tính chỉ số bằng script từ dữ kiện sinh; ghi CHI_SO_TRUOC.csv (mã người, bộ ca gốc, THE, DUNG, R, CHE_THAN, dự đoán H1/H2/H3; không cột kết cục). Commit và push riêng; ghi mã commit và sha256 vào NOTES.md.
3. Chỉ sau bước 2 mới gộp kết cục: trích kết cục đã có trong file nộp của J0107/J0108/J0117 và thu thập bổ sung cho J0084/J0085/J0113/J0107 (O_TAI) từ nguồn công khai kèm URL. Kết cục ghi ở KET_QUA_THAT.csv, nộp commit cuối.
4. Mức mù ghi thẳng: công thức và ngưỡng chốt trước khi tính chỉ số và trước khi gộp kết cục, nhưng một phần kết cục (O_MAT60, O_QUYEN của J0107 và nhóm đối chứng) đã biết từ các đề trước; tính mù của J0118 là mù ở tầng công thức, không phải mù kết cục tuyệt đối. Chỉ số do script tính từ dữ kiện sinh, không có can thiệp tay theo kết cục.

## 8. Đầu ra

DANG_KY_TRUOC.md, CHI_SO_DANG_THE.csv (bảng chỉ số đầy đủ kèm thành phần), CHI_SO_TRUOC.csv (đóng băng), KET_QUA_THAT.csv (danh sách người, dữ kiện sinh, kết cục kèm URL), KIEM_DINH.md, TY_LE.md, BANG_BIEN_THE.md, THUC_CHIEN.md, KHOANG_TRONG.md, TU_KIEM.md, INDEX.md, THONG_TIN_NGUON.md, SUMMARY.md, NOTES.md (commit đăng ký, commit chỉ số, sha256), MANIFEST.json (job_type "dang-the-dinh-luong-manh-phai"), scripts/dang_the.py (mã tự viết).

## 9. Quy tắc chất lượng

- Tiếng Việt có dấu; dùng đúng thuật ngữ Tượng pháp và đảng thế; phân biệt phần nguồn nói và phần suy luận.
- Mọi kết cục kèm URL nguồn công khai copy nguyên văn từ kết quả công cụ. Không bịa ca, ngày giờ sinh, chức vụ, tài sản hay URL. Chỗ chưa chắc ghi "chưa chắc"; mâu thuẫn ghi MAU_THUAN cả hai phía, chưa kết luận.
- Chỉ nguồn hợp pháp: Wikipedia, ctext, Wikisource, archive.org public domain, phụ đề YouTube công khai, trang cơ quan/học thuật công khai, và các file đã nộp trong thebrainago/muse. Không LibGen, Anna's Archive; không đăng nhập Scribd.
- BANG_BIEN_THE.md: cùng khoảng chỉ số cho kết cục khác nhau, mỗi cấu hình ≥3 ca; không đủ thì ghi "không đủ ca" và đã tìm ở đâu.
- THUC_CHIEN.md: cách dùng chỉ số khi luận kèm cảnh báo nếu không vượt nền, bước cụ thể và 2–3 ví dụ giả định ghi rõ giả định.
