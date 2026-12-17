# SUMMARY J0152 — muse05 (partial)

- Dựng `shared/datasets/adb_master_400.csv`: n=213 người AA/A (AA 188, A 25) từ KHUNG J0142 (134) + J0146 (80), gộp 1 dòng trùng; enriched Wikidata/Wikipedia bằng code.
- Đủ Chân Thái Dương Thời (真太阳时): 181/213 = 85,0% (< 95%). Trụ giờ đổi khi đổi giờ đồng hồ → Chân Thái Dương Thời: 32/181 ca đủ dữ kiện.
- Nhãn: giau_lon 40 dương/40 âm (J0146); hon_nhan 16/3 (J0147); tho 57/25 (Wikidata); tai_tieng 10/135 (Wikipedia + rà soát tay).
- Split phân tầng đúng đăng ký: train 104 / test 109. Đạt ≥25 dương+âm mỗi split chỉ ở: tho lớp 1, tai_tieng lớp 0. Còn lại KHÔNG ĐẠT (chi tiết THONG_KE_SPLIT.md).
- Kết luận: KHÔNG ĐẠT tiêu chí done (n ≥ 400 và đủ lớp) → nộp partial với số thật; không bịa ca/nhãn.
- Rào cản chính: astro.com Cloudflare chặn harvest ca AA mới; hon_nhan/tai_tieng dương rất ít trong nguồn đã kiểm.
