# J0138 — U2_DANH_GIA (đánh giá thành phần U2 qua J0084 → J0117 → J0132)

U2 là mệnh đề cửa sổ biến cố lớn bất lợi: một biến cố thuộc danh mục đã đăng ký (bệnh nặng, tai nạn nghiêm trọng, tù tội/giam giữ, mất chức hoặc buộc rời vị trí, phá sản/mất tài sản lớn, mất vợ/chồng/con/cha/mẹ) xảy ra trong cửa sổ tuổi do quy tắc chọn đại vận đưa ra. File này đánh giá U2 qua ba chặng, tính lại từ file chi tiết; mọi con số có nguồn trong `BANG_G1.csv`.

## Chặng 1 — J0084/J0108: tín hiệu sinh giả thuyết, chưa phải phép thử U2

J0084 luận mù 15 nhân vật chính trị–quân sự nổi tiếng, mỗi người 5 mệnh đề do người luận tự chọn theo cấu trúc lá số, đóng băng trước khi chấm. Dạng gốc không tính nền: trúng chặt 18/75 = 24,0%, trúng mở rộng 60/75 = 80,0% (`runs/muse02/J0084/CHAM_DIEM.md`, `TY_LE.md`).

J0108 ánh xạ các mệnh đề đó thành mệnh đề nhị phân và chấm lại: 49/74 = 66,2% so trung bình hoán vị 46,9% (p = 0,001). Tín hiệu tập trung ở mệnh đề ứng kỳ theo cửa sổ tuổi — tuổi mất trong cửa sổ và biến cố trong cửa sổ gộp 25/30 = 83,3% (p = 0,001), với nền chéo theo loại 25,6% cho cửa sổ tuổi mất và 51,6% cho cửa sổ biến cố — trong khi mệnh đề phi ứng kỳ chỉ đạt 24/44 = 54,5% (p = 0,22) (`runs/muse02/J0108/ANH_XA_NHAN_DINH.csv`, `TY_LE_NEN.md`).

Chặng này sinh giả thuyết ứng kỳ nhưng không kiểm chứng U2: mẫu 15 người dưới ngưỡng 20, loại mệnh đề do người luận tự chọn sau khi thấy lá số, và ánh xạ nhị phân được làm khi kết cục đã biết. Giá trị của nó là chỉ ra thành phần nào đáng đưa vào phép thử tiền cứu: cửa sổ biến cố theo đại vận.

## Chặng 2 — J0117: U2 là thành phần mô tả trong một phép thử mà tiêu chí chính không đạt

J0117 đăng ký trước trên 27 người ít nổi tiếng đã mất, với bốn mệnh đề cửa sổ U1–U4 và tiêu chí chính là tỷ lệ gộp. Kết quả gộp: 20/92 = 21,7% so nền chéo 15,8%, p = 0,0549 theo phép hoán vị gốc (`runs/muse02/J0117/TY_LE.md`); tính lại bằng `code/tinh_lai_g1.py` cho cùng tỷ lệ và nền chéo, p = 0,0759 ở 20000 lần hoán vị. Cả hai p đều ≥ 0,05 nên tiêu chí chính không đạt.

Trong phép thử đó, U2 đạt 9/27 = 33,3% so nền chéo 10,5%, p = 0,0030 ở phép hoán vị gốc và p = 0,001 khi tính lại. Khi loại biến cố biên giới và biến cố nguồn yếu, U2 còn 7/27 = 25,9% và vẫn đạt ý nghĩa (p gốc 0,0070; tính lại 0,008). Các thành phần còn lại không đạt: U1 tuổi mất 2/27 = 7,4% (p = 0,9411), U3 hôn nhân 2/11 = 18,2% so nền chéo 19,2%, U4 đỉnh nghề 7/27 = 25,9% (p = 0,2827); hai câu cố định F1/F2 đều dưới nền.

Vì tiêu chí đăng ký của J0117 là gộp U1–U4, kết quả U2 ở chặng này là phát hiện cấp thành phần trong một phép thử không đạt tiêu chí chính — đủ để biện minh một phép lặp lại riêng, chưa đủ để kết luận U2 đúng. Điểm mạnh của chặng này là U2 đứng vững qua độ nhạy biên giới; điểm yếu là 11/27 người không có biến cố định năm nào, làm nền chéo thấp (10,5%) và sức mạnh thống kê hạn chế.

## Quy tắc có giữ nguyên văn không

Quy tắc chọn cửa sổ U2 và danh mục biến cố 4.2 trong `runs/muse02/J0132/DANG_KY_TRUOC.md` trùng nguyên văn với `runs/muse02/J0117/DANG_KY_TRUOC.md`: chọn đại vận trước tuổi 75 mà thể hoặc dụng bị xung/hình/hại/xuyên phá mạnh nhất, ưu tiên vận phá trạng thái làm công đã thành hoặc vận tặc thần đáo vị khi cục bổ nhiều tặc ít; hai vận ngang nhau thì lấy vận sớm hơn. Danh mục biến cố và điều kiện biến cố phải định năm được cũng giữ nguyên. Ở mức văn bản quy tắc, J0132 là phép lặp lại đúng quy tắc của J0117.

Ở mức quy trình dự đoán, hai đề khác nhau ở ba điểm đã ghi trong đăng ký của J0132:

- **Tiêu chí chính**: J0117 chấm gộp U1–U4; J0132 đưa U2 thành tiêu chí chính duy nhất. Đây là thay đổi đúng hướng kiểm chứng một phát hiện thành phần, và nó được chốt trước khi chọn mẫu chi tiết.
- **Tổng hợp nhóm luận**: J0117 chia mẫu cho ba nhóm luận; J0132 cho cả ba nhóm luận toàn bộ mẫu và lấy cửa sổ chính thức là trung vị ba nhóm. Trung vị được chốt trong đăng ký, nên hợp lệ, nhưng nó là một phần của quy trình đã cho kết quả đạt — không nhóm đơn lẻ nào đạt ý nghĩa.
- **Mật độ biến cố của mẫu**: J0132 có 27/30 người có biến cố định năm so với 16/27 ở J0117, nên nền chéo cao hơn gấp đôi (22,8% so 10,5%). Tỷ lệ trúng thô tương đương (36,7% so 33,3%) nhưng khoảng cách trên nền hẹp hơn.

Biến cố biên giới cũng khác chất: ở J0117 chúng là rời vị trí dưới bách hại/di tản cưỡng bức và một biến cố mất mẹ nguồn yếu; ở J0132 chúng gồm mất mẹ tuổi già, gãy hàm thể thao, bị loại khỏi tuyển rồi được chọn lại, và chuyển giao điều hành dàn nhạc không có quyết định cách chức. Định nghĩa biên giới được áp dụng nhất quán trong từng đề, nhưng độ mềm của biến cố biên giới ở J0132 cao hơn.

## Chặng 3 — J0132: U2 đạt tiêu chí chính đã đăng ký, nhưng mong manh

J0132 lặp lại U2 trên 30 người ít nổi tiếng đã mất từ ba khung mẫu khác J0117, không trùng người. Kết quả chính tính lại khớp file gốc: 11/30 = 36,7% so nền chéo 22,8%, p = 0,0390 với 1000 lần hoán vị seed 20261219 đúng như mã của J0132. Tiêu chí đăng ký — tỷ lệ trúng cao hơn nền chéo và p < 0,05 — đạt.

Độ bền của kết quả này thấp ở bốn điểm, đều tính lại được từ `runs/muse02/J0132/NHAN_DINH_TRUOC.csv` và `SU_KIEN.csv`:

- **Biến cố biên giới**: loại biến cố đánh dấu biên giới thì còn 7/30 = 23,3% so nền chéo 17,2%, p = 0,2268. Bốn trong mười một ca trúng chỉ trúng nhờ biến cố biên giới.
- **Dịch cửa sổ**: dịch −2 năm giữ 11/30 (p tính lại 0,0509; p gốc 0,0440), dịch +2 năm còn 10/30 (p tính lại 0,1249; p gốc 0,1409). Cửa sổ không bền theo cả hai chiều dịch.
- **Nhóm luận đơn lẻ**: ba nhóm đạt 33,3%, 26,7%, 30,0% với p lần lượt 0,1528, 0,1918, 0,1768 theo `TY_LE.md` của J0132. Cửa sổ từng nhóm không nằm trong file đã nộp nên J0138 không kiểm chứng độc lập được các số này; theo số đã báo, phần đồng thuận trung vị mang tín hiệu chứ không phải từng quy trình luận riêng lẻ.
- **Độ chính xác Monte Carlo**: p = 0,0390 đến từ 1000 lần hoán vị. Tính lại 100000 lần bằng cùng cách xáo cửa sổ cho p ≈ 0,0495 — vẫn dưới 0,05 nhưng sát ngưỡng đến mức sai số của chính phép hoán vị gốc là một phần đáng kể của khoảng cách tới ngưỡng.

Hai mệnh đề tham khảo trong cùng đề tiếp tục không đạt: U1 tuổi mất 6/30 = 20,0% (p = 0,1568), U4 đỉnh nghề 3/30 = 10,0% (p = 0,964). Quy tắc tuổi mất và đỉnh nghề theo đại vận ở dạng hiện tại nên đóng lại, không cứu bằng mẫu thứ tư.

## Gộp hai mẫu

Gộp J0117 và J0132 theo phân tích phụ đã ghi trong đăng ký J0132, tính lại từ cửa sổ và biến cố của cả hai đề: U2 đạt 20/57 = 35,1% so nền chéo 17,0%, p = 0,0010. Khi loại biến cố biên giới ở cả hai mẫu: 14/57 = 24,6% so nền chéo 13,6%, p = 0,0060. Hướng kết quả nhất quán giữa hai mẫu độc lập và mẫu gộp vẫn đạt ý nghĩa sau khi loại biên giới — đây là bằng chứng tiền cứu mạnh nhất cho một thành phần Manh Phái trong kho đầu vào.

Giới hạn của mẫu gộp phải ghi thẳng: nó là phân tích phụ, trộn hai mẫu có mật độ biến cố và nền chéo khác nhau, và một nửa của nó (J0117) đến từ phép thử mà tiêu chí chính gộp không đạt. Mẫu gộp củng cố hướng tín hiệu; nó không thay thế một phép kiểm chứng khẳng định độc lập.

## Kết luận về U2

**U2 đã lặp lại được một lần ở vai trò tiêu chí chính duy nhất, nhưng chưa được khẳng định.** Bằng chứng hiện có gồm: một tín hiệu ứng kỳ sinh giả thuyết ở mẫu nhỏ J0084, một thành phần vượt hoán vị trong phép thử gộp không đạt của J0117, một lần đạt tiêu chí đăng ký trên mẫu mới độc lập ở J0132, và mẫu gộp hai mẫu đạt ý nghĩa kể cả khi loại biến cố biên giới. Chống lại việc khẳng định ngay: lần đạt duy nhất ở vai trò tiêu chí chính mất ý nghĩa khi loại biến cố biên giới, phụ thuộc cửa sổ đồng thuận trung vị, không bền theo dịch cửa sổ +2 năm, và p chính xác cao nằm sát ngưỡng.

Những gì còn thiếu để khẳng định U2:

- Một mẫu khẳng định độc lập lớn hơn, với cỡ mẫu tính theo hiệu ứng sau khi loại biên giới chứ không theo hiệu ứng thô của J0132.
- Định nghĩa biến cố chặt chốt trước khi thu thập: mất cha/mẹ chỉ tính khi người trong mẫu dưới một ngưỡng tuổi cố định, bệnh/chấn thương cần chứng cứ mức nặng độc lập, mất vị trí cần quyết định chính thức hoặc mất nguồn thu chính có tài liệu, và cái chết của chính người trong mẫu tách khỏi danh mục chính.
- Một quy trình dự đoán đóng băng duy nhất, hoặc quy trình đồng thuận được đăng ký kèm điều kiện độ bền, thay vì chỉ trung vị hậu kỳ của ba nhóm — dù trung vị của J0132 đã được chốt trước.
- Xử lý giờ sinh và lá số ba trụ ghi trước trong đăng ký, cùng sàn độ dày hồ sơ biến cố độc lập với việc có biến cố hay không, để nền chéo không bị kéo bởi tiểu sử mỏng.
- Vùng quyết định chốt trước: đạt thì U2 được khẳng định ở độ phân giải thập niên; không đạt thì đóng hướng G1 này, không thêm mẫu cứu thứ tư.

Cho tới khi phép kiểm chứng đó chạy, cách dùng đúng của U2 là hẹp: cửa sổ U2 chỉ là ứng viên thập niên có biến cố bất lợi với độ chính xác đã đo ở mức trên, không dùng để dự báo năm cụ thể hay loại biến cố cụ thể cho một lá số cá nhân, và không dùng để suy ra kết luận quan/tài/thọ. Thiết kế phép kiểm chứng khẳng định nằm ở `DE_XUAT_TIEP.md`; quyết định cỡ mẫu của thiết kế đó đang chờ chủ việc và J0138 không tự chọn thay.
