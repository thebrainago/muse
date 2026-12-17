# TY_LE J0145

Mẫu 100, train 56 (đoản thọ 27), test 44 (đoản thọ 21, nền đa số test 52,3%). Thử 167 luật trên train.

Luật khóa `luc_hop >= 16`: train bắn 5, đúng 4, precision 80,0%, coverage 8,9%; hoán vị lặp chọn luật p = 0,4595. Test một lần: bắn 3, đúng 3, precision 100%, coverage 6,8%, Wilson 95% [43,9%; 100%], p hoán vị 0,0967.

Tiêu chí ≥ 70% đăng ký: precision ≥ 70% đạt danh nghĩa, nhưng cận dưới Wilson 43,9% không vượt nền 52,3%, p không < 0,05, coverage 6,8% < 20% và bắn 3 < 10. **KHÔNG ĐẠT.**

Đối chứng nhị phân trên test: co_xung precision 52,4% coverage 47,7%; co_che 45,0% / 90,9%; co_hop 53,1% / 72,7% — quanh nền. Thang lực không nâng độ chính xác ngoài mẫu ở coverage có ích; điểm cao chỉ ở đuôi bắn rất ít ca.

Đường precision–coverage test theo ngưỡng luc_hop: >=2: 53,1%/72,7%; >=5: 50,0%/54,5%; >=8: 42,9%/31,8%; >=10: 44,4%/20,5%; >=12: 66,7%/13,6%; >=13: 75,0%/9,1%; >=17: 100%/6,8%. Đường cong không đơn điệu, hợp với nhiễu mẫu nhỏ hơn là thang lực thật.
