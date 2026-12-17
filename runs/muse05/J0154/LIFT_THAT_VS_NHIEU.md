# J0154 — LIFT THẬT LẶP LẠI ĐƯỢC VS NHIỄU (muse05)

Quyết định theo tiêu chí đã đăng ký (`DANG_KY_TRUOC.md`, mục 3): promote cần
precision ≥70% + n_fired ≥15 + Wilson dưới > nền + q<0,05 trên test khóa.
Không luật nào đạt (J0153: 0/10) → xét nhánh (b): q<0,10 ở đợt 2, hoặc lift
+5..+15 điểm phần trăm (pp) so với nền cùng hướng ở ≥2 bài toán hoặc cả hai
đợt. Lift = precision − nền, tính bằng code từ `results.json` của J0153
(`code/audit.py`).

## Lift từng luật J0153 (test / train)

| Luật | Bài | Lift test (pp) | Lift train (pp) | Bắn test/train | q | Phân loại |
|---|---|---|---|---|---|---|
| MP01 Tài Khố mở ở Chủ | giau_lon | +14,8 | +44,7 | 5 / 1 | 1,000 | Ứng viên yếu nhất — xem dưới |
| MP02 Thực chế Sát (Chủ) | giau_lon | +11,9 | −12,4 | 7 / 7 | 1,000 | Nhiễu: đổi dấu train→test |
| MP03 Tỷ Kiếp đoạt Tài không chế | giau_lon | — (0 bắn) | +55,3 (1 ca) | 0 / 1 | 1,000 | Không có dữ liệu |
| MP04 Lộc không xung | tho | −38,1 | −7,6 | 7 / 9 | 1,000 | Ngược hướng đăng ký |
| MP05 Ấn Khố mở ở Chủ | tho | +33,3 | +0,7 | 1 / 4 | 1,000 | Nhiễu mẫu nhỏ (bắn 1 ca) |
| MP06 Tân chế Chủ | tai_tieng | +6,4 | −3,7 | 39 / 35 | 0,299 | Nhiễu: đổi dấu, không qua FDR |
| MP07 Chủ chế ≥2 | tai_tieng | +1,1 | −2,0 | 51 / 47 | 1,000 | Chỉ là lớp đa số (nền 91%) |
| MP08 Hợp công Chủ | hon_nhan | −4,2 | 0,0 | 8 / 5 | 1,000 | Không lift; mẫu n=9 |
| MP09 Phá công | hon_nhan | 0,0 | 0,0 | 9 / 5 | 1,000 | Không lift; mẫu n=9 |
| MP10 Hóa công Thực→Tài→Quan | giau_lon | +0,9 | −0,7 | 26 / 22 | 1,000 | Không lift |

## Đợt 1 nhìn lại bằng cùng thước

- J0145 `luc_hop ≥16`: lift test +47,7pp (100% vs nền 52,3%) nhưng bắn đúng
  3 ca, Wilson dưới 43,9% < nền. Họ hàng của nó trong bộ lọc J0150 (dò 5.874
  luật) có precision phát triển 90% rồi **bắn 0 ca** trên tập xác nhận mới.
  Đây là nhiễu do dò nhiều luật, không lặp lại được.
- J0146 R10 (tài về Chủ hợp): lift test −2,2pp. J0147 R12: −6,3pp.
  J0149 `luc_hop ≤3`: −40,1pp. Không luật đợt 1 nào có lift dương lặp lại.

## Kết luận nhánh (b)

**Không đặc trưng/luật nào thỏa tiêu chí lift thật lặp lại được.** Cụ thể:

- Không luật nào có q<0,10 (nhỏ nhất là MP06 q=0,299, và train của MP06 đổi
  dấu âm).
- Ba luật có lift test trong băng +5..+15pp (MP01, MP02, MP06) đều chỉ ở
  **một** bài toán; MP02 và MP06 đổi dấu ở train. MP01 cùng dấu ở train nhưng
  train chỉ bắn 1 ca — không đếm được là lặp lại. Đợt 1 không có luật trùng
  định nghĩa với MP01 để đối chiếu hai đợt (R10 của J0146 khác định nghĩa và
  lift âm).
- MP01 (Tài Khố được khai ở Chủ → giàu lớn) là **ứng viên yếu duy nhất đáng
  giữ lại để kiểm trên mẫu mới hoàn toàn**, vì: lift test lớn nhất trong băng
  đăng ký (+14,8pp), phát biểu cổ điển rõ (開庫), định nghĩa code không tùy
  biến ngưỡng. Nhưng với 5 ca bắn trên test, đây là tín hiệu cần kiểm chứng
  thêm, không phải lift đã lặp lại.

Vì không có luật đạt chuẩn nghiêm, **không viết gói `ready/`**, không đề xuất
promote luật nào vào huyen-hoc.
