# J0143 — ĐĂNG KÝ TRƯỚC: Kiểm chứng khẳng định U2 (Manh Phái, cổng G1), cỡ mẫu n = 120

**Trạng thái văn bản:** bản đăng ký do J0140 soạn (`runs/muse02/J0140/DANG_KY_TRUOC_U2_KHANG_DINH.md`), được J0143 dùng nguyên văn quy tắc, định nghĩa, nền, hoán vị và tiêu chí, chỉ chốt cỡ mẫu **n = 120 (30 người mỗi khung)** theo đề bài J0143, điền mã đề và ngày đăng ký. File này được commit và push riêng trước khi chọn mẫu chi tiết; mã commit và sha256 ghi ở `NOTES.md` của J0143. J0140 không chọn mẫu, không lập lá số mẫu mới và không mở tiểu sử nào của mẫu; kiểm tra khung ngày 16/12/2026 ghi ở `KHUNG_MAU.md`/`KHUNG_MAU.csv` của J0140.

- Đề chạy thật: J0143, muse02. Môn: Manh Phái (Bát Tự). Cổng: G1. Cỡ mẫu: n = 120 (4 khung × 30 người).
- Thời điểm đăng ký: 2026-12-17 (Asia/Bangkok), trước khi chọn mẫu chi tiết, trước khi lập lá số, trước khi xem bất kỳ tiểu sử nào của mẫu mới. Kiểm tra khung đã thực hiện ngày 16/12/2026 và ghi ở `KHUNG_MAU.md`/`KHUNG_MAU.csv` của J0140. Ngày chụp các danh sách Wikipedia của khâu chọn mẫu J0143 ghi ở `NHAN_VAT.csv`/`NOTES.md` của J0143.
- Cam kết: quy tắc U2, mẫu, định nghĩa kết cục, cách chấm, nền chéo, hoán vị và tiêu chí dưới đây chốt tại thời điểm đăng ký. Không đổi quy tắc, trọng số thuật toán hay tiêu chí sau khi xem kết quả. Phân tích ngoài đăng ký, nếu có, ghi rõ là hậu nghiệm.

## 1. Câu hỏi nghiên cứu

Hai mẫu tiền cứu độc lập đã cho U2 (biến cố lớn bất lợi trong cửa sổ đại vận phá trạng thái làm công, quy tắc 6/7) vượt nền: J0117 đạt 9/27 = 33,3% so với nền chéo 10,5% (p hoán vị 0,0030), J0132 đạt 11/30 = 36,7% so với nền chéo 22,8% (p = 0,0390); gộp 57 người đạt 35,1% so với nền 17,0% (p = 0,0010), loại biến cố biên giới còn 24,6% so với 13,6% (p = 0,0060) (`runs/muse02/J0132/TY_LE.md`, `runs/muse02/J0138/U2_DANH_GIA.md`). Tuy vậy J0132 mất ý nghĩa khi loại biến cố biên giới (7/30 = 23,3%, p = 0,2268), không nhóm luận đơn lẻ nào đạt ý nghĩa, dịch cửa sổ +2 năm làm mất ý nghĩa, và p tính lại 100000 lần hoán vị là khoảng 0,0495, sát ngưỡng. U1 (cửa sổ tuổi mất), U4 (đỉnh nghề), câu hỏi nhị phân cố định và chỉ số đảng thế tĩnh v1 đều không vượt nền ở các mẫu tiền cứu và đã đóng. Đề chạy thật là kiểm chứng khẳng định duy nhất cho U2: mẫu mới lớn hơn, định nghĩa biến cố chặt hơn, quy trình luận giữ nguyên trung vị ba nhóm làm tiêu chí chính, thuật toán đơn lẻ đóng băng ở `THUAT_TOAN_U2.md`/`code/u2_algo.py` chấm như phân tích phụ trên cùng mẫu. Kết quả quyết định G1 theo vùng kết luận ở mục 6.2: đạt thì U2 được khẳng định ở mức thành phần ứng kỳ; không đạt thì toàn bộ chương trình G1 đóng lại, không chạy thêm mẫu thứ tư để cứu.

## 2. Quy tắc U2 đóng băng và định nghĩa biến cố chặt

Quy tắc chọn cửa sổ chép đúng từ `runs/muse02/J0117/DANG_KY_TRUOC.md` qua `runs/muse02/J0132/DANG_KY_TRUOC.md`, không sửa:

- U2 (biến cố lớn bất lợi): một biến cố thuộc danh mục ở 2.1 xảy ra trong cửa sổ. Quy tắc chọn: đại vận (trước tuổi 75) mà thể hoặc dụng bị xung/hình/hại/xuyên phá mạnh nhất, ưu tiên vận phá trạng thái làm công đã thành (quy tắc 7) hoặc vận tặc thần đáo vị khi cục bổ nhiều tặc ít (quy tắc 6). Nếu hai vận ngang nhau, lấy vận sớm hơn.
- Cửa sổ rộng tối đa 10 năm (tuổi cuối − tuổi đầu ≤ 9); tuổi = năm sự kiện − năm sinh; U2 trúng khi có ít nhất một biến cố thuộc danh mục chính trong cửa sổ. Cửa sổ là khoảng tuổi đóng [tuổi đầu, tuổi cuối], nằm trọn trong một đại vận hoặc ghi rõ bắc qua hai đại vận kề nhau kèm lý do. "Trước tuổi 75" hiểu là tuổi đầu của vận < 75; vận xét bắt đầu từ đại vận đầu tiên, không có sàn tuổi dưới.
- Quy tắc 6 và 7 là quy tắc luận của J0009 (`runs/muse02/J0009/QUY_TRINH_LUAN.md` bước 4 và bước 13): quy tắc 6 — cục bổ nhiều tặc ít thì vận tặc thần đáo vị là vận ứng; quy tắc 7 — vận phá trạng thái làm công đã thành (chế/hợp đang thành công bị vận xung phá) là vận ứng biến cố.

### 2.1. Danh mục biến cố chính (chặt)

Giữ khung danh mục của J0117/J0132 (bệnh nặng, tai nạn nghiêm trọng, tù tội/giam giữ, mất chức/buộc rời vị trí, phá sản/mất tài sản lớn, mất vợ/chồng/con/cha/mẹ), sửa bốn điểm đã gây tranh cãi ở J0132 (`runs/muse02/J0132/KHOANG_TRONG.md`):

- **Mất người thân:** chỉ tính khi người mất là cha/mẹ/vợ/chồng/con và người trong mẫu dưới 50 tuổi tại thời điểm đó. Mất cha/mẹ khi người trong mẫu từ 50 tuổi trở lên chuyển xuống danh mục phụ.
- **Bệnh/chấn thương:** chỉ tính khi có bằng chứng mức nặng độc lập: nhập viện, phẫu thuật, mất khả năng làm việc từ 6 tháng trở lên, hoặc chấm dứt sự nghiệp. Bệnh/chấn thương không có bằng chứng mức nặng chuyển xuống danh mục phụ.
- **Mất vị trí:** chỉ tính khi có quyết định chính thức (sa thải, buộc từ chức, cách chức, giải thể tổ chức, mất giấy phép) hoặc mất nguồn thu chính từ 1 năm trở lên có nguồn ghi. Rời vị trí không rõ lý do, áp lực không có quyết định chính thức chuyển xuống danh mục phụ.
- **Tử vong của chính người đó:** tách khỏi danh mục chính, báo riêng như phân tích phụ (mục 6.3). Tử vong do tai nạn, ám sát, chiến tranh, bệnh nặng vẫn ghi nhận với loại biến cố tương ứng ở danh mục phụ tử vong, không tính vào tiêu chí chính.
- **Tù tội/giam giữ và phá sản/mất tài sản lớn:** giữ nguyên danh mục gốc, mỗi biến cố cần năm xác định được từ nguồn; biến cố không rõ năm không tính.

### 2.2. Danh mục phụ (biên giới)

Thu thập và chấm riêng, báo cáo song song, không trộn vào tiêu chí chính: mất người thân ngoài điều kiện tuổi ở 2.1; bệnh/chấn thương không có bằng chứng mức nặng; rời vị trí không có quyết định chính thức; tử vong của chính người đó (báo riêng theo loại). Mỗi biến cố gắn cờ loại (bệnh/tai nạn, mất vị trí, mất người thân, tù tội, tài sản, tử vong) và cờ danh mục chính/phụ ngay khi thu thập, theo định nghĩa trên, không gắn cờ sau khi chấm.

### 2.3. Cửa sổ đối chứng âm U4

U4 (đỉnh nghề) với quy tắc chọn nguyên văn J0117: đại vận mà quan/ấn/tài làm công mạnh nhất ở chủ vị hoặc chế được đối tượng lớn nhất (quy tắc 5, 10, 13), ưu tiên vận quan ấn tương sinh hoặc tài đảng thành thế. U4 chấm trên cùng danh mục chặt như đối chứng âm: kỳ vọng không vượt nền; nếu U4 cũng vượt nền, toàn bộ quy trình chọn vận bị nghi ngờ là bắt mật độ biến cố chứ không bắt cơ chế. U1 không ghi ở đề này vì đã đóng sau hai mẫu tiền cứu (p = 0,94 và 0,16).

## 3. Mẫu

### 3.1. Tiêu chuẩn chung

- Đã mất trước 2026-01-01; sinh từ 1850 trở đi; ngày sinh dương lịch đầy đủ (ngày/tháng/năm) kèm URL; có bài tiểu sử riêng.
- Sàn độ dày nghề nghiệp: ít nhất ba mốc nghề nghiệp có năm ghi được từ bài tiểu sử hoặc trang cơ quan/hội nghề (vị trí, tác phẩm, giải thưởng nghề). Sàn độ dày chỉ dựa trên mốc nghề nghiệp, không dựa trên sự hiện diện của biến cố bất lợi, để không chọn mẫu theo chính kết cục đang đo.
- Không thuộc danh sách loại trừ ở 3.3; không trùng người đã chọn ở khung trước theo quy tắc khử trùng chéo ở 3.2.

### 3.2. Bốn khung mẫu và hai phương án cỡ mẫu

Mẫu gồm bốn khung công khai, mỗi khung **30 người (phương án n = 120 đã chốt)**:

1. Nữ toán học, trang Wikipedia "List of women in mathematics" — 582 người đủ điều kiện theo năm, lát cắt ngày sinh 15/19, trùng loại trừ 3, ước lượng qua lọc khoảng 328.
2. Nhà thiên văn, riêng danh sách "Brief alphabetical list" trong trang Wikipedia "List of astronomers" (904 mục; không dùng bảng Notable astronomers, không dùng mục Others) — 362 người duy nhất đủ điều kiện, lát cắt 19/20, trùng loại trừ 3, ước lượng qua lọc khoảng 274.
3. Nữ nhạc sĩ, trang Wikipedia "List of women composers by name" — 841 người duy nhất đủ điều kiện, lát cắt 19/20, trùng loại trừ 0, ước lượng qua lọc khoảng 642.
4. Đại kiện tướng cờ vua, trang Wikipedia "List of chess grandmasters" — 260 người đủ điều kiện, 259/260 có ngày sinh đầy đủ trên bảng, trùng loại trừ 9, ước lượng qua lọc khoảng 246.

Chi tiết số đếm, URL, số duyệt ước lượng và giới hạn ở `KHUNG_MAU.md`/`KHUNG_MAU.csv` của J0140. Sau loại trừ và lọc ngày sinh theo cận dưới Wilson 95%, cả bốn khung đều còn trên 240 người qua lọc, đủ cho phương án n = 120 (30 người mỗi khung). Trùng chéo giữa bốn khung chính là 1 người (Dorothy Geneva Styles, giữa khung 1 và khung 3).

Khung dự phòng theo thứ tự: (1) nhà thực vật học, trang "List of botanists" — 214 người đủ điều kiện, lát cắt 16/20, trùng loại trừ 1; (2) nhà toán học — 26 trang Wikipedia:WikiProject Mathematics/List of mathematicians (X) với X chạy A đến Z, duyệt theo thứ tự trang chữ cái A→Z rồi theo thứ tự mục trên trang, người xuất hiện ở nhiều trang chữ cái chỉ tính một lần ở lần xuất hiện đầu tiên; riêng trang chữ A có 191 người đủ điều kiện, lát cắt 18/20, trùng loại trừ 0. Khung dự phòng chỉ kích hoạt khi một khung chính cạn trước khi đủ số người.

Quy tắc duyệt từng khung: sắp theo họ A→Z theo tên hiển thị trên danh sách; duyệt lần lượt; lấy người thỏa 3.1; bỏ qua và ghi lý do người không thỏa (chưa mất, sinh trước 1850, thiếu ngày sinh đầy đủ, không đạt sàn độ dày, thuộc loại trừ, trùng khung trước). Khử trùng chéo: duyệt các khung theo thứ tự 1 → 2 → 3 → 4; người đã được chọn ở khung trước bị loại ở khung sau với lý do "trùng khung trước". Dừng khi đủ số người của khung; khung cạn trước khi đủ thì bù từ khung dự phòng theo thứ tự và ghi rõ. Đề chạy thật phải chốt ngày chụp danh sách Wikipedia hoặc lưu bản chụp trong hồ sơ của đề đó.

Kỳ vọng ghi trước: nữ khoảng 53% mẫu; năm sinh khoảng 32% sinh 1850–1899, 59% sinh 1900–1949, 9% sinh từ 1950; lệch thực tế báo cáo trong SUMMARY. Phân tầng theo khung, theo giới và theo khoảng năm sinh là phân tích phụ bắt buộc (mục 6.3).

### 3.3. Danh sách loại trừ (không dùng lại)

Loại trừ mọi người đã dùng ở J0084 (15), J0107 (24), J0117 (27), J0123 (24) và J0132 (30), danh sách tên đầy đủ kèm đường dẫn file nguồn ở `KHUNG_MAU.md` của J0140, cộng các danh sách còn lại của mục 3.3 đăng ký J0132 (J0085, J0113, nhóm đối chứng J0108, J0119, J0121) theo tên đầy đủ trong chính file đó. Các mục trong nguồn gốc chỉ ghi họ được hiểu theo tên đầy đủ xác định từ ngữ cảnh các danh sách gốc; cụ thể Jean E. Rubin và Helen C. Rockefeller không thuộc loại trừ, các mục bị loại tương ứng là Vera Rubin và John D. Rockefeller.

### 3.4. Dữ kiện sinh và lá số

- Khâu chọn mẫu chỉ xác minh dữ kiện sinh (ngày sinh, năm mất để xác nhận đã mất, giới) và sàn độ dày nghề nghiệp kèm URL; không thu thập biến cố đời.
- Ngày sinh tranh cãi: ghi MAU_THUAN cả hai phía kèm URL, chọn phía được nhiều nguồn độc lập xác nhận hơn làm chính, lập thêm lá số biến thể cho phía còn lại và luận dự đoán biến thể riêng, đưa vào độ nhạy.
- Giờ sinh: chỉ dùng khi có căn cứ mức (a)/(b) (hồ sơ sinh, nguồn tiểu sử ghi giờ); còn lại luận ba trụ. Giờ 12:00 trên trang chiêm tinh không tính là giờ sinh.
- Lá số: lunar_python, sect=1 (ngày đổi lúc 23:00), năm/tháng theo tiết khí; đại vận theo can năm âm/dương và giới; tuổi vận tính theo hiệu số năm.
- Mã NV01–NV120 gán theo thứ tự xáo trộn seed 20261220; bảng mã ↔ tên chỉ nằm trong NHAN_VAT.csv nộp ở commit cuối.

## 4. Luận đoán mù

### 4.1. Cửa sổ chính (trung vị ba nhóm)

- Ba nhóm luận độc lập, mỗi nhóm luận toàn bộ mẫu từ bản tóm tắt ẩn danh (giới, ba/bốn trụ, dãy đại vận theo tuổi kèm can/chi), không nhận tên, năm sinh, tiểu sử; không dùng web; không đoán danh tính.
- Mỗi nhóm ghi cho mỗi người: cửa sổ U2, cửa sổ U4 đối chứng, đại vận chọn, cơ chế (quy tắc số + cấu trúc + vận).
- Cửa sổ chính thức: trung vị của tuổi đầu và trung vị của tuổi cuối trong ba nhóm; nếu bề rộng sau trung vị > 9, rút tuổi cuối về tuổi đầu + 9. Đại vận chọn của cửa sổ chính thức là đại vận chứa trung điểm cửa sổ. Cơ chế chính thức ghi cơ chế của nhóm có cửa sổ gần trung vị nhất. Tỷ lệ trúng từng nhóm báo ở độ nhạy.

### 4.2. Cửa sổ phụ (thuật toán đơn lẻ đóng băng)

Trên cùng bản tóm tắt ẩn danh, một người chạy thuật toán (không thuộc ba nhóm luận) chạy `code/u2_algo.py` của J0140 đúng bản đã đóng băng, theo đặc tả `THUAT_TOAN_U2.md` của J0140: phiếu G theo sáu quan hệ làm công, điểm phá A1–A8, điểm cứu giải R1–R7, chọn vận điểm ròng cao nhất (hòa thì tổng A cao hơn, vẫn hòa lấy vận sớm hơn), đoạn cửa sổ theo điểm ròng can/chi. Đầu ra mỗi ca: vận chọn, cửa sổ, bảng điểm từng vận, phiếu G, một dòng cơ chế ghi mã A/R đã kích hoạt kèm quy tắc 6 hoặc 7. Sửa trọng số, bảng tra hay điều kiện G sau khi xem kết cục bị cấm; mọi sửa đổi là một thuật toán mới cần đăng ký riêng.

Ghi thẳng kỳ vọng về cửa sổ phụ: trên lá số J0132, thuật toán trùng đại vận với trung vị ba nhóm ở 13/30 ca và trùng đúng cửa sổ ở 7/30 ca (`THUAT_TOAN_U2.md` của J0140). Cửa sổ phụ vì vậy là một quy trình dự đoán khác cửa sổ chính, không phải bản sao cơ học của nó; kết quả phụ được diễn giải theo mục 6.3 mục 1.

### 4.3. Đóng băng dự đoán

NHAN_DINH_TRUOC.csv gồm ma_ca, loai (U2 chính; U2 phụ thuật toán; U4 đối chứng), cua_so_tuoi, dai_van_chon, co_che; kèm phiếu G và bảng điểm thuật toán. Không cột kết quả thật. Commit và push riêng trước khi mở tiểu sử; ghi mã commit và sha256 vào NOTES.md.

## 5. Thu thập sự kiện và chấm

- Tuổi = năm sự kiện − năm sinh. Năm mất lấy theo nguồn thẩm quyền cao nhất; tranh cãi ghi MAU_THUAN, chấm theo phía nhiều nguồn độc lập xác nhận hơn, kèm độ nhạy.
- Mỗi biến cố một URL, ghi năm, loại biến cố và cờ danh mục chính/phụ theo mục 2.1–2.2 ngay khi thu thập. Khâu thu thập sự kiện không mở NHAN_DINH_TRUOC.csv và không chấm trúng/trượt.
- Người không có biến cố danh mục chính nào định năm được: U2 chính tính trượt, báo riêng số người này theo khung.
- U2 trúng khi có ít nhất một biến cố danh mục chính có tuổi thuộc cửa sổ. U4 trúng khi tuổi đỉnh nghề thuộc cửa sổ U4; đỉnh nghề = năm đầu tiên đạt tầng vị thế cao nhất bền vững trong nghề chính, mốc thay thế ghi để chạy độ nhạy.

## 6. Nền chéo, hoán vị, tiêu chí và vùng kết luận

### 6.1. Nền chéo và hoán vị

- Nền chéo U2: cửa sổ của người i chấm trên tiểu sử người j với mọi cặp i≠j (120×119 lượt), lấy trung bình tỷ lệ trúng. Tính riêng cho cửa sổ chính, cửa sổ phụ và U4.
- Hoán vị: xáo trộn gán cửa sổ ↔ tiểu sử 1000 lần, seed 20261220; p = (số lần hoán vị ≥ quan sát + 1)/1001; báo trung bình và phân vị 95%; kiểm tra phân vị 95% bằng chạy lại đúng seed — hai lần phải khớp.
- Khoảng tin cậy Wilson 95% cho tỷ lệ trúng chính và chênh nền.

### 6.2. Tiêu chí chính duy nhất và vùng kết luận (chốt trước)

Tiêu chí chính: U2 cửa sổ chính trên danh mục biến cố chặt — tỷ lệ trúng > nền chéo VÀ p hoán vị < 0,05.

- **Đạt:** tiêu chí chính đạt, đồng thời kiểm tra độ bền đăng ký trước không lật kết luận: dịch cửa sổ ±2 năm (cả hai đầu cùng dịch) không làm mất ý nghĩa ở cả hai chiều, và ít nhất một khung mẫu con có hướng dương (trúng > nền chéo của khung đó). Khi đó U2 được coi là khẳng định ở mức thành phần ứng kỳ; G1 mở lại ở mức hệ thống chỉ cho thành phần ứng kỳ. Không dùng cửa sổ U2 để luận năm cụ thể hay loại biến cố cụ thể cho từng lá số — độ phân giải đã đo là thập niên.
- **Không đạt:** p ≥ 0,10 ở tiêu chí chính, hoặc p trong [0,05; 0,10) nhưng chênh nền < 8 điểm. Khi đó U2 hạ xuống "tín hiệu hai mẫu nhỏ không lặp lại ở mẫu khẳng định" và toàn bộ chương trình G1 đóng lại — không chạy thêm mẫu thứ tư để cứu, không sửa quy tắc U2 trên cùng dữ kiện này.
- **Vùng xám:** p trong [0,05; 0,10) và chênh nền ≥ 8 điểm thì kết luận "chưa kết luận". Việc duy nhất được phép tiếp theo là phân tích gộp ba mẫu đã đăng ký ở 6.3 mục 7; mọi phân tích khác trên mẫu này ghi rõ là hậu nghiệm.

### 6.3. Phân tích phụ đăng ký trước (chỉ báo cáo, không đổi tiêu chí chính)

1. Cửa sổ phụ thuật toán đơn lẻ trên danh mục chặt: tỷ lệ trúng, nền chéo, p hoán vị. Kết quả dương là bằng chứng quy trình đơn lẻ thay được đồng thuận ba nhóm; kết quả âm ghi rõ có thể do trọng số đóng băng sai, không tự nó bác quy tắc 6/7.
2. Danh mục phụ (biên giới) với cửa sổ chính: đo xem tín hiệu có nằm ở biến cố biên giới không.
3. Tách theo loại biến cố (bệnh/tai nạn, mất vị trí, mất người thân): mỗi loại một phép hoán vị riêng, báo p thô kèm ghi chú đa kiểm định. Tử vong báo riêng như một loại.
4. Đối chứng âm U4 trên danh mục chặt (mục 2.3).
5. Phân tầng theo khung mẫu, theo giới, theo khoảng năm sinh (1850–1899 / 1900–1949 / 1950+): tỷ lệ trúng, nền chéo và chênh từng tầng.
6. Độ nhạy: dịch cửa sổ ±2 năm; tỷ lệ trúng từng nhóm luận; lá số biến thể cho ca MAU_THUAN ngày sinh; mốc đỉnh nghề thay thế cho U4; loại từng khung một (leave-one-frame-out).
7. Gộp ba mẫu (chỉ kích hoạt ở vùng xám, hoặc báo cáo như phân tích phụ nếu tiêu chí chính đạt/trượt rõ): chấm lại sự kiện J0117 và J0132 theo danh mục chặt mục 2.1 từ hồ sơ sự kiện đã nộp của hai đề đó (phân loại lại theo loại và tuổi theo quy tắc cơ học của 2.1, không thu thập sự kiện mới), gộp với mẫu này, tính tỷ lệ trúng, nền chéo và hoán vị trên mẫu gộp. Ghi rõ đây là phân tích phụ đã đăng ký, không đổi tiêu chí chính của từng đề.

### 6.4. Lực thống kê kỳ vọng và cỡ mẫu đã chốt n = 120 (ghi trước)

Mô phỏng Monte Carlo đúng phép hoán vị (1000 lượt mỗi ô, mô hình tuổi sự kiện cụm quanh giữa đời — cận thận trọng): kịch bản trung tâm trúng 24,6% vs nền 13,6% (hiệu ứng loại biên giới gộp J0117+J0132) cho lực đạt 0,67 ở n = 60, **0,90 ở n = 100**, 0,92 ở n = 120; kịch bản khung đều 20% vs 10% cho 0,92 ở n = 100; kịch bản co lại 18% vs 10% cho 0,77 ở n = 100 và 0,84 ở n = 120; kịch bản chênh 6,4 điểm (20% vs 13,6%) cho 0,45 ở n = 100 — cỡ mẫu này không cứu được hiệu ứng nhỏ đến vậy, và đó là giới hạn đã biết trước khi chạy. Xác suất rơi vào vùng xám ở n = 100 và n = 120 khoảng 0,00 ở mọi kịch bản đã mô phỏng: kết quả kỳ vọng là dứt khoát đạt hoặc dứt khoát không đạt. Phương án n = 120 mua thêm khoảng 0,02–0,07 lực ở kịch bản trung tâm và co lại so với n = 100, đổi lại 20 ca duyệt/chấm thêm; chủ việc đã chốt n = 120 khi giao J0143.

## 7. Trình tự đóng băng và mức mù

1. DANG_KY_TRUOC.md (file này, đã chốt n = 120, mã đề J0143 và ngày 2026-12-17) commit và push trước khi chọn mẫu chi tiết; ghi mã commit và sha256 vào NOTES.md. Kiểm tra khung 16/12/2026 đã thực hiện trước bước này và ghi ở `KHUNG_MAU.md` của J0140; kiểm tra khung chỉ đếm năm và kiểm tra ngày sinh đầy đủ trên infobox, không đọc tiểu sử.
2. Chọn mẫu (chỉ dữ kiện sinh và sàn độ dày nghề nghiệp), lập lá số, luận đoán mù ba nhóm và chạy thuật toán đơn lẻ; NHAN_DINH_TRUOC.csv commit và push riêng trước khi mở tiểu sử.
3. Chỉ sau bước 2 mới thu thập sự kiện thật và chấm.
4. Mức mù ghi thẳng trong TU_KIEM.md của đề chạy thật: người luận và người chạy thuật toán chỉ nhận lá số ẩn danh; mẫu ít nổi tiếng nên khả năng nhận diện thấp nhưng không bằng không; khâu chọn mẫu biết tên nhưng không thu biến cố; khâu sự kiện không mở dự đoán.

## 8. Đầu ra của đề chạy thật

DANG_KY_TRUOC.md, NHAN_DINH_TRUOC.csv, NHAN_VAT.csv, SU_KIEN.csv (biến cố thật + năm + loại + cờ danh mục + URL), CA.md, CHAM_DIEM.md, TY_LE.md, SO_SANH_J0117_J0132.md, BANG_BIEN_THE.md, THUC_CHIEN.md, KHOANG_TRONG.md, TU_KIEM.md, INDEX.md, THONG_TIN_NGUON.md, SUMMARY.md, NOTES.md (commit đăng ký, commit nhận định, sha256), MANIFEST.json (job_type "kiem-chung-u2-manh-phai"), code/ (mã tự viết lập lá số, thuật toán U2 và thống kê).

## 9. Quy tắc chất lượng

- Tiếng Việt có dấu; dùng đúng thuật ngữ Tượng pháp và đảng thế; phân biệt phần nguồn nói và phần suy luận.
- Mọi ca, ngày sinh, biến cố kèm URL nguồn công khai copy nguyên văn từ kết quả công cụ. Không bịa ca, ngày giờ sinh hay URL. Chỗ chưa chắc ghi "chưa chắc"; mâu thuẫn ghi MAU_THUAN cả hai phía, chưa kết luận.
- Chỉ nguồn hợp pháp: ctext, Wikisource, archive.org public domain, phụ đề YouTube công khai, Wikipedia, trang cơ quan/hội nghề công khai. Không LibGen, Anna's Archive; không đăng nhập Scribd.
- Làm đủ và kỹ, không làm qua loa: mỗi file phân tích có nội dung thật, SUMMARY khớp số liệu file chi tiết.
- BANG_BIEN_THE.md: cùng cấu hình vận cho kết cục khác nhau, mỗi cấu hình ≥ 3 ca; không đủ thì ghi "không đủ ca" và đã tìm ở đâu.
- THUC_CHIEN.md: cách dùng quy tắc U2 khi luận kèm cảnh báo theo kết quả của chính đề này, bước cụ thể và 2–3 ví dụ giả định ghi rõ giả định.
- Chỉ nhân vật công khai đã mất theo đề; không luận lá số người đang sống được chỉ định riêng.
- Kết luận ghi thẳng đạt hay không đạt theo vùng kết luận mục 6.2, không cứu kết quả bằng phân tích hậu nghiệm.
