# J0146 — Chấm điểm test (một lần, sau khóa luật)

- Mẫu: n=80 (giàu lớn=40, đối chứng=40); train=34 (giàu 18/đối chứng 16), test=46 (giàu 22/đối chứng 24).
- Rodden: {'A': 14, 'AA': 66}.
- Luật khóa R10 `tai_ve_chu_hop`: train precision 77.8% (7/9), coverage 26.5%.
- **Test: precision 50.0% (6/12), coverage 26.1%, Wilson 95% [25.4%, 74.6%], nền lớp đa số test 52.2%, p hoán vị 0.5617 (2000 lần, lặp lại chọn luật trên train mỗi lần).**
- Tiêu chí ≥70%: precision ≥70%, cận dưới Wilson > nền, p<0,05, fired test ≥ 10 (=max(20% n_test, 10)). Kết luận: **KHÔNG ĐẠT**.
- Luật precision test cao nhất (chỉ mô tả, không phải luật khóa): R20 `tai_count>=1 & tai_hu=0 & che_sach` precision 60.0% (9/15), coverage 32.6%.
- Số luật đã thử: 20. Không sửa luật sau khi thấy test.
