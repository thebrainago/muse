# DANG_KY_TRUOC — J0121 (đăng ký trước khi lập nhận định và đối chiếu)

## Mẫu
24 người đã mất, ít nổi tiếng hơn mẫu J0086/J0111, có giờ sinh công khai kèm mức tin cậy, 12 nữ 12 nam, không trùng J0086/J0111 và danh sách loại trừ của đề. Danh sách chốt: Ada Lovelace, Florence Nightingale, Helen Keller, Amelia Earhart, Virginia Woolf, Agatha Christie, Simone de Beauvoir, Hannah Arendt, Ella Fitzgerald, Billie Holiday, Janis Joplin, Sylvia Plath, Alan Turing, Charles Darwin, Sigmund Freud, Carl Jung, Vincent van Gogh, Oscar Wilde, Franz Kafka, James Joyce, Ernest Hemingway, F. Scott Fitzgerald, Louis Armstrong, Duke Ellington.
Giờ sinh lấy nguồn công khai thứ cấp, ghi độ tin cậy từng ca; ca giờ yếu vẫn giữ, tách tầng khi chấm. Mức mù: người luận có thể biết tiểu sử một số người; nhận định sinh bằng quy tắc cơ học cố định dưới đây để hạn chế chọn hậu nghiệm.

## Mệnh đề ứng kỳ (cửa sổ tuổi, Vimshottari Lahiri, năm 365 ngày)
- V1 cưới lần đầu: cửa sổ 5 năm đầu tiên trong tuổi 18-45 thuộc mahadasha của Shukra hoặc chủ nhà 7 (lấy mốc bắt đầu muộn hơn trong hai mốc: đầu dasha, tuổi 18; nếu dasha ngắn hơn, cửa sổ vẫn 5 năm từ mốc đó).
- V2 biến cố lớn bất lợi (bệnh nặng, tù/bức hại, phá sản, mất người thân gần, tai nạn, khủng hoảng nghề): cửa sổ 5 năm đầu tiên sau tuổi 20 thuộc mahadasha chủ nhà 6/8/12 hoặc Shani/Mangala.
- V3 đỉnh nghề/thăng tiến lớn: cửa sổ 5 năm đầu tiên trong tuổi 25-60 thuộc mahadasha chủ nhà 10 hoặc Surya/Guru.
- V4 tuổi mất: cửa sổ 10 năm đầu tiên sau tuổi 50 thuộc mahadasha chủ nhà 2/7/8 (maraka); nếu không có, cửa sổ 60-70.
Chấm trúng khi tuổi sự kiện thật nằm trong cửa sổ (bao gồm hai đầu).

## Câu nhị phân cố định
- F1 thọ trên 70. Dự đoán 1 nếu Shani ở kendra/trikona hoặc Guru ở nhà 1/5/9.
- F2 hôn nhân bền ít nhất 15 năm không ly hôn. Dự đoán 1 nếu Shukra ở kendra/trikona và Mangala không ở nhà 7/8.

## Tỷ lệ nền, hoán vị, tiêu chí
- Nền cửa sổ: độ dài cửa sổ chia khoảng tuổi khả thi (V1 5/28, V2 5/50, V3 5/36, V4 10/41) và nền chéo chấm cửa sổ người này trên tuổi sự kiện người khác.
- Nền câu cố định: max(p,1-p) trên mẫu; kèm nền 50%.
- Hoán vị lá số/tiểu sử 10000 lần, seed 20261216, p=(số lần >= quan sát +1)/10001, báo trung bình và phân vị 95 kiểm bằng cùng seed.
- Vượt nền chỉ khi tỷ lệ trúng ứng kỳ cao hơn nền chéo và p hoán vị <0,05. Ngoài ra kết luận không vượt nền.
- Không sửa nhận định sau đối chiếu; phân tích phụ ghi hậu nghiệm.
