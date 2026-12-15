# J0117 — TY_LE (tỷ lệ nền, nền chéo, hoán vị)

Thiết kế và tiêu chí theo DANG_KY_TRUOC.md (commit đăng ký fea151fad538a593463409422ec5d08bf9e1f567). Nhận định đóng băng tại commit 25c16b57f36123060829045e3c5eff56b93060dd, sha256 NHAN_DINH_TRUOC.csv = 3a6ba57340308d2f5f045567795e60ee7a4caa95c949220d868a8fc09ab7e086. Mẫu: 27 người (9 nữ, 9 người sinh sau 1930, cả 27 lá số 3 trụ). Mệnh đề chấm được: U1 27, U2 27, U3 11 (16 ca KHONG_KIEM_DUOC vì không xác định được năm sự kiện hôn nhân; 2 ca chưa từng cưới tính trượt), U4 27; gộp U = 92. Cửa sổ rộng trung vị 10 năm (trung bình 8,79; min 5, max 10).

## 1. Kết quả chính

| Loại | Trúng | Tỷ lệ trúng | Nền chéo | Hoán vị: trung bình | Hoán vị: phân vị 95% | p |
|---|---|---|---|---|---|---|
| U1 tuổi mất trong cửa sổ | 2/27 | 7,4% | 108/702 = 15,4% | 14,9% | 25,9% | 0,9421 |
| U2 biến cố lớn bất lợi trong cửa sổ | 9/27 | 33,3% | 74/702 = 10,5% | 11,4% | 22,2% | 0,0030 |
| U3 biến cố hôn nhân trong cửa sổ | 2/11 | 18,2% | 55/286 = 19,2% | 19,3% | 36,4% | 0,6983 |
| U4 đỉnh nghề trong cửa sổ | 7/27 | 25,9% | 142/702 = 20,2% | 20,1% | 33,3% | 0,2547 |
| **Gộp U1–U4** | **20/92** | **21,7%** | **379/2392 = 15,8%** | **15,9%** | **21,7%** | **0,0549** |

Hoán vị: xáo trộn gán lá số ↔ tiểu sử 1000 lần, seed 20261217; p = (số lần ≥ quan sát + 1)/1001. Phân vị 95% kiểm lại bằng cách chạy lại đúng seed: khớp (21,7% cả hai lần).

Tiêu chí vượt nền đã đăng ký: tỷ lệ gộp U cao hơn nền chéo gộp VÀ p hoán vị gộp < 0,05. Kết quả: 21,7% > 15,8% (đạt vế một) nhưng p = 0,0549 ≥ 0,05 (không đạt vế hai).

**Kết luận: KHÔNG VƯỢT NỀN theo tiêu chí đăng ký trước. Tín hiệu ứng kỳ của J0084 không lặp lại trên mẫu tiền cứu này.**

## 2. Nhóm đối chiếu cố định

| Câu | Trúng | Tỷ lệ | Nền max(p, 1−p) | p (tỷ lệ CO thật) |
|---|---|---|---|---|
| F1 mất trước 70 tuổi | 9/27 | 33,3% | 59,3% | 40,7% (11/27 mất trước 70) |
| F2 từng ly hôn | 10/25 | 40,0% | 92,0% | 8,0% (2/25 từng ly hôn; 2 ca không kiểm được) |

Cả hai câu cố định đều dưới nền, nhất quán với J0107 và nhóm đối chứng J0108: câu nhị phân cố định không mang thông tin vượt nền.

## 3. Đọc kết quả theo từng loại (mô tả, không đổi tiêu chí)

- **U1 (cửa sổ tuổi mất) thất bại rõ**: 7,4%, dưới cả nền chéo 15,4% và trung bình hoán vị 14,9% (p = 0,94). Người luận hệ thống đặt cửa sổ mất muộn (14/27 cửa sổ bắt đầu từ 70 tuổi; trung vị điểm giữa cửa sổ 75,5) trong khi 11/27 người mất trước 70. Đây là thành phần mạnh nhất của J0084 trong chấm lại J0108 (THO_CUA_SO 76,9%) nhưng ở phép thử tiền cứu này nó đảo ngược thành dưới mức ngẫu nhiên. Hai ca trúng: NV05 (mất 72, cửa sổ 71–80), NV23 (mất 86, cửa sổ 83–92).
- **U2 (biến cố lớn bất lợi) là thành phần duy nhất vượt hoán vị**: 33,3% so nền chéo 10,5%, p = 0,0030. Chín ca trúng: NV11, NV13, NV14, NV15, NV17, NV19, NV21, NV26, NV27. Cần đọc cùng hai lưu ý: (i) 11/27 người không có biến cố nào được ghi nhận có năm, nên nền chéo của U2 thấp một phần do tiểu sử mỏng chứ không chỉ do cửa sổ; hoán vị đã tính đến cấu trúc này vì nó giữ nguyên phân bố biến cố khi xáo trộn. (ii) Hai trong chín ca trúng dựa vào biến cố biên giới định nghĩa (NV14 rời Coimbatore 1939 sau bách hại nghề nghiệp; NV15 di tản cưỡng bức 1947) — loại hai biến cố này cùng biến cố mất mẹ 1941 nguồn yếu của NV14 thì U2 còn 7/27 = 25,9%, p = 0,0070, gộp U còn 18/92 = 19,6% so nền chéo 15,4%, p gộp = 0,159. Tín hiệu U2 đứng vững qua độ nhạy này nhưng theo đăng ký, phân tích từng loại chỉ là mô tả; tiêu chí chính là gộp U.
- **U3 không có tín hiệu và mẫu số nhỏ**: 18,2% so nền chéo 19,2%. Chỉ 11/27 ca chấm được; năm cưới của kỳ thủ và nhiều giáo sư không được ghi công khai. Ba cửa sổ U3 bắt đầu trước khung 15–60 đã đăng ký (NV13: 9–18; NV15: 10–19; NV18: 10–19) — sai lệch quy tắc chọn cửa sổ của người luận, chấm theo cửa sổ đã đóng băng, ghi nhận tại TU_KIEM.
- **U4 cao hơn nền chéo nhưng không qua hoán vị**: 25,9% so 20,2%, p = 0,2547.

## 4. Nhóm phụ (mô tả)

- Nữ: 9/34 = 26,5%; nam: 11/58 = 19,0%.
- Sinh sau 1930: 3/27 = 11,1%; sinh trước 1930: 17/65 = 26,2%. Nhóm sinh sau 1930 gồm 7 kỳ thủ và 2 nhà khoa học nữ; tiểu sử kỳ thủ mỏng về biến cố và hôn nhân, và đỉnh nghề cờ vua đến sớm (tuổi đỉnh 23–42) trong khi cửa sổ U4 thường đặt ở vận quan ấn giữa đời — lệch pha nghề là yếu tố bối cảnh, xem BANG_BIEN_THE.
- Nhóm có giờ sinh: không có (0/27 có giờ tin cậy) — không tách được.

## 5. Độ nhạy đã đăng ký

- Dịch cửa sổ ±2 năm: gộp U giữ nguyên 20/92 = 21,7% cả hai chiều.
- Loại U3 của người chưa từng cưới khỏi mẫu số: 20/90 = 22,2%.
- Mốc đỉnh nghề thay thế cho U4: 16/92 = 17,4% (thấp hơn mốc chính — mốc thay thế theo đỉnh danh tiếng muộn hơn làm U4 trượt thêm).
- Ngày sinh thay thế (11 phương án cho 10 ca nhạy): nhận định mù trên lá số thay thế trúng 8 mệnh đề so với 10 của lá số chính trên cùng các ca (tính theo phương án thay thế tốt nhất của NV19); ngày sinh thay thế không cứu kết quả.
- Loại biến cố biên giới (mục 3): gộp 19,6%, p = 0,159.

## 6. Kết luận cho cổng G1

Phép thử tiền cứu đăng ký trước trên mẫu ít nổi tiếng không xác nhận tín hiệu ứng kỳ của J0084 theo tiêu chí đã chốt: gộp U1–U4 không vượt nền (p = 0,0549). Thành phần cửa sổ thọ (U1) — thành phần mạnh nhất trong chấm lại J0084 — không lặp lại. Thành phần biến cố bất lợi (U2) cho tín hiệu vượt hoán vị ngay cả sau độ nhạy biến cố biên giới, nhưng đó là quan sát từng loại trong một phép thử mà tiêu chí chính đã không đạt; muốn khẳng định U2 cần một phép thử tiền cứu mới đăng ký U2 làm tiêu chí chính, với định nghĩa biến cố chặt hơn và mẫu có tiểu sử biến cố đầy đủ hơn. Chi tiết so sánh ở SO_SANH_J0084.md.
