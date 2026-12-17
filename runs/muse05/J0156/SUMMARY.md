# J0156 — SUMMARY (partial)

Khung thật J0152 n=213 (<400); 181 dòng đủ tọa độ+múi giờ có lá số (test 95). `lanh_dao` không có nhãn → không đăng ký TV04/TV09. Đăng ký trước 8 luật, khóa, chấm test một lần. **Không luật nào đạt cổng thăng hạng.**

| Luật | Bài→hướng | test n | fired | precision | coverage | nền | Fisher p | perm p | q BH | Cổng |
|---|---|---|---|---|---|---|---|---|---|---|
| TV01 | giau_lon→1 | 42 | 13 | 0,538 | 0,310 | 0,500 | 0,500 | 0,499 | 0,889 | KHÔNG |
| TV02 | giau_lon→0 | 42 | 9 | 0,778 | 0,214 | 0,500 | 0,065 | 0,065 | 0,520 | KHÔNG |
| TV03 | giau_lon→1 | 42 | 7 | 0,714 | 0,167 | 0,500 | 0,205 | 0,197 | 0,547 | KHÔNG |
| TV05 | hon_nhan→0 | 9 | 4 | 0,500 | 0,444 | 0,222 | 0,167 | 0,170 | 0,547 | KHÔNG |
| TV06 | hon_nhan→1 | 9 | 1 | 1,000 | 0,111 | 0,778 | 0,778 | 0,772 | 0,889 | KHÔNG |
| TV07 | tho→1 | 42 | 9 | 0,667 | 0,214 | 0,690 | 0,725 | 0,724 | 0,889 | KHÔNG |
| TV08 | tho→0 | 42 | 11 | 0,182 | 0,262 | 0,310 | 0,931 | 0,926 | 0,931 | KHÔNG |
| TV10 | tho→0 | 42 | 7 | 0,286 | 0,167 | 0,310 | 0,713 | 0,710 | 0,889 | KHÔNG |

- Gần nhất: TV02 precision 77,8% nhưng Wilson_lo 0,453 < nền 0,500 và q=0,520 → KHÔNG ĐẠT. TV07/TV08/TV10 dưới hoặc sát nền (lift âm).
- Train→test co lại rõ: TV03 train precision 0,250 (n_fired=4) lên test 0,714 (n_fired=7) — mẫu bắn quá nhỏ để kết luận; TV02 train 0,400 → test 0,778.
- Ablation giờ: 49/181 ca đổi cung Mệnh (Chân Thái Dương Thời vs giờ đồng hồ); precision giờ đồng hồ trên test: TV01 0,333, TV02 0,500, TV03 0,750, TV05 0,667, TV06 1,000, TV07 0,667, TV08 0,300, TV10 0,429.
- Ablation xáo ngày sinh (1.000 lần): % lần xáo ≥ precision thật — TV01 45,8%, TV02 1,1%, TV03 17,4%, TV05 8,3%, TV06 52,8%, TV07 62,6%, TV08 87,4%, TV10 58,0%. Chỉ TV02 có precision thật cao hơn rõ rệt so với xáo ngày, nhưng vẫn trượt cổng vì q_BH và Wilson_lo.
- Kết luận: 8 luật cổ điển đã đăng ký **không luật nào vượt nền một cách có ý nghĩa thống kê sau hiệu chỉnh đa so sánh** trên test khóa của khung n=213 này. Đây là kết quả âm tính có giá trị; cần khung ≥400 và nhãn lanh_dao/hon_nhan đầy đủ hơn để kiểm lại.
- Chi tiết: TY_LE.md, KET_QUA.csv/json, ABLATION.md; verify.py tái tạo đúng mọi số (VERIFY OK).
