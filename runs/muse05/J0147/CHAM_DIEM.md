# CHAM_DIEM J0147 — muse05

Trình tự: đăng ký trước (commit c12ab8f82e053c6dd669cf660fa9a12624209bc5, sha256 DANG_KY_TRUOC.md 7879911b9e2fd5415cd60bb61437d469f643274e7d162d5ce0861d4d39dbd3a1) → thu thập dữ kiện hôn nhân từ Wikipedia/Wikidata cho khung UV001–UV134 → chọn luật chỉ trên train bằng code/chon_luat.py → khóa luật + dự đoán test (commit c4ed6d8cb208c28ba6a7a0134c2f0fb0a0d3dc1f; sha256 LUAT_KHOA.md 906da80ddda46264b66ec1c91c50ebeb8cd7fa442ce61dd398e6a0f78a1f0d44, DU_DOAN_TEST.csv dd2e26877c5f4e85fa417fd397567ec16ba15a74df07d120d2b95117dbe489a7) → chấm test một lần bằng code/cham.py.

Câu A (luật khóa R12: sao phối ngẫu không có trong tàng can của nhật chi → dự đoán bất ổn): test n=16, bắn 8, đúng 4, precision 50,0%, coverage 50,0%, Wilson 95% [21,5%; 78,5%], nền đa số 56,3%, p hoán vị (lặp lại chọn luật trên train, 2000 lần, seed 20261217) = 0,477. **KHÔNG ĐẠT** tiêu chí ≥70% đã đăng ký (precision < 70%, Wilson dưới không vượt nền, p không < 0,05). Mẫu phân loại được chỉ n=28 (< 80 mục tiêu) nên job nộp partial.

Câu B (ứng kỳ, tập test): 33 sự kiện cưới/ly hôn, hit_any (T1–T5) 21,2% (7/33), thấp hơn nền năm ngẫu nhiên tuổi 18–60 của chính người đó 31,3%; p hoán vị năm sự kiện cùng giới = 0,96. Không có bằng chứng ứng kỳ.
