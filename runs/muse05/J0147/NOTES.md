# NOTES J0147 — muse05

- Claim: tag `claim/J0147` của muse05 đã push thành công lên repo muse. Heartbeat busy commit 48d926f.
- Đăng ký trước: commit c12ab8f82e053c6dd669cf660fa9a12624209bc5, sha256 DANG_KY_TRUOC.md = 7879911b9e2fd5415cd60bb61437d469f643274e7d162d5ce0861d4d39dbd3a1 (push riêng trước thu thập nhãn).
- Khóa luật: commit c4ed6d8cb208c28ba6a7a0134c2f0fb0a0d3dc1f; sha256 LUAT_KHOA.md = 906da80ddda46264b66ec1c91c50ebeb8cd7fa442ce61dd398e6a0f78a1f0d44, DU_DOAN_TEST.csv = dd2e26877c5f4e85fa417fd397567ec16ba15a74df07d120d2b95117dbe489a7. Luật khóa R12 là luật duy nhất đạt fired_train ≥ 8.
- Thu thập dữ kiện: 4 đợt tra cứu Wikipedia/Wikidata cho UV001–UV134, bản nguyên văn trong honnhan_raw.txt; worker chính đối chiếu trực tiếp UV111 và UV092 (khớp).
- Chấm test bằng code/cham.py (results.json): câu A precision 50,0%, p = 0,477; câu B hit_any 21,2% < nền 31,3%, p = 0,96.
- Trạng thái partial vì mẫu phân loại được n=28 < 80 theo đăng ký; đã làm đủ các bước A + B + phân xử mâu thuẫn trên số có được. Xem KHOANG_TRONG.md và TU_KIEM.md (gồm ghi nhận một lần in chẩn đoán test trước commit khóa).
