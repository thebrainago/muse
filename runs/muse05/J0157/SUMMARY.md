# SUMMARY — J0157 Human Design v2 engine

| Hạng mục | Kết quả thật |
|---|---|
| Engine `humandesign_v2.py` (API bắt buộc) | Xong: `compute_hd_chart(dt_utc, node="true", design_arc_deg=88.0)`, `extract_hd_features` |
| Thiên văn | `pyswisseph` 2.10.03, kinh độ biểu kiến nhiệt đới địa tâm; Design giải chia đôi < 1 giây cung |
| Unit test (`python3 -m unittest test_humandesign_v2`) | **21/21 đạt (100%)** |
| Lá số tham chiếu công khai | **7** (Einstein, Curie, Monroe, Dalí, Hemingway, Kahlo, Ra Uru Hu), khớp **7/7** toàn bộ Type/Authority/Profile/cổng Mặt Trời P-D/cổng Trái Đất P-D |
| Sai số nghiệm Design | 0,08″–0,93″ (đều < 1″); khoảng cách 86,9–91,7 ngày, không cố định 88 ngày |
| Rave Mandala | Thứ tự 64 cổng của đề khớp 3 nguồn công khai độc lập; bảng tại `mandala_table.csv` |
| Kênh/trung tâm | 36 kênh, 9 trung tâm theo bảng chuẩn (akarion + 2 nguồn đối chiếu) |
| Ablation | `design_arc_deg` thay đổi được (phục vụ J0158); `node="mean"` dùng Mean Node |

- Điểm mạnh: 7/7 lá số công khai khớp mọi trường; quy tắc "đường nối motor→Throat" theo thành phần liên thông giải đúng Curie (MG) và Ra (Manifestor) — nối trực tiếp sẽ sai cả hai.
- Điểm yếu chính: tập tham chiếu thiếu Authority Sacral/Self-Projected/Mental và chưa có đối chiếu Ego trực tiếp; kinh độ chưa đối chiếu VSOP87 độc lập — xem KHOANG_TRONG.md.
- File: humandesign_v2.py, test_humandesign_v2.py, ENGINE_README.md, TEST_REPORT.md, reference_charts.csv (7 dòng kèm nguồn), mandala_table.csv, example_features.json, SUMMARY.md, MANIFEST.json, NOTES.md, KHOANG_TRONG.md, DANG_KY_TRUOC.md.
- Kết luận: đạt tiêu chí đăng ký trước (≥15 test pass, ≥6 lá số tham chiếu khớp). Không kiểm luật thống kê trong job này.
