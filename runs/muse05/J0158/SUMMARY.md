# SUMMARY — J0158 Human Design kiểm định (PARTIAL)

Khung thật n=213 (<400); 181 dòng đủ múi giờ có lá số (test có nhãn `giau_lon` n=40, 20/20). `lanh_dao` trống toàn bộ, `nghe_thuat`/`ly_hon` chưa thu thập → chỉ đăng ký và kiểm 3 giả thuyết trên `giau_lon`. **Không luật nào đạt cổng thăng hạng.**

| Luật | Bài→hướng | test n | fired | precision | coverage | nền | Fisher p | perm p | q BH | Cổng |
|---|---|---|---|---|---|---|---|---|---|---|
| HD01 | giau_lon→1 | 40 | 14 | 0,500 | 0,350 | 0,500 | 0,629 | 0,631 | 0,629 | KHÔNG |
| HD02 | giau_lon→1 | 40 | 6 | 0,667 | 0,150 | 0,500 | 0,331 | 0,330 | 0,496 | KHÔNG |
| HD07 | giau_lon→1 | 40 | 26 | 0,615 | 0,650 | 0,500 | 0,048 | 0,048 | 0,144 | KHÔNG |

- Gần nhất: HD07 precision 61,5% nhưng Wilson_lo 0,425 < nền 0,500 và q=0,144 → KHÔNG ĐẠT. HD01 đúng bằng nền (lift 0,000). HD02 bắn quá ít (6 < 15).
- Train→test: HD01 train 0,286 → test 0,500; HD02 train 0,000 → test 0,667 (mẫu bắn quá nhỏ); HD07 train 0,531 → test 0,615.
- Ablation Design: precision 45°/135° thấp hơn 88° ở cả 3 luật nhưng khoảng cách nhỏ và không luật nào qua cổng ở 88° nên không có gì để thăng hạng.
- Ablation xáo ngày sinh: % lần xáo ≥ precision thật — HD01 60,9%, HD02 32,7%, HD07 3,8%.
- Kết luận: 3 giả thuyết cổ điển đã đăng ký **không luật nào vượt nền một cách có ý nghĩa sau hiệu chỉnh đa so sánh** trên test khóa của khung n=213 này. Kết quả âm tính có giá trị; cần khung ≥400 và nhãn `lanh_dao`/`nghe_thuat`/`ly_hon` đầy đủ để kiểm lại.
- Chi tiết: TY_LE.md, KET_QUA.csv/json, ABLATION.md; verify.py tái tạo đúng mọi số (VERIFY OK).
