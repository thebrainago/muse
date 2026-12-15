# J0013 — Thông tin sách

- Tên sách: *Phaladeepika* (bìa, PDF 1).
- Tác giả: Mantreswara (bìa ghi "By Mantreswara", PDF 1; trang kết PDF 265 in "Mantrewara", xem mục Chưa chắc của notes/28).
- Dịch giả: Panditabushana V. Subrahmanya Sastri B.A., Asst. Secretary to the Government of Mysore (Retd.) (PDF 1).
- Ngôn ngữ: tiếng Anh, thuật ngữ Phạn chuyển tự Latin; sách tự giới thiệu là bản tóm lược giáo lý của Atri, Parasara và các tác giả khác (PDF 3).
- Nguồn trong muse-inbox: `books/chiem-tinh-phaladeepika/` tại commit `4b3f89bfc2d2305a44a8ab688e7bb83222a0e9fa` của `thebrainago/muse-inbox`.
- Nguồn gốc theo INFO.md: Scribd document 31645824, chủ việc tải ngày 2026-12-15; sách có bản quyền, chỉ dùng học cá nhân trong repo riêng tư. Job này không dùng tài khoản Scribd và không đưa file sách hay toàn văn lên repo công khai.
- Số trang: 265 trang PDF.
- Phạm vi đã làm: toàn bộ trang PDF 1–265 — PDF 1 bìa, PDF 2 mục lục 28 Adhyaya, PDF 3–265 thân sách Adhyaya I–XXVIII.
- SHA-256 file sách: `6fef063d4e860b5f32caf8cd9ac86f8dfc5571f3fb035dcd1bba2180821ce249` (khớp INFO.md).
- Kích thước: 551.984 byte; khổ trang 612 × 792 pt (letter); PDF 1.3, không mã hóa; Title metadata "Microsoft Word - Document1", Producer Acrobat Distiller 5.0 (pdfinfo).

## Cách lấy chữ

- Lớp chữ: **text**. Dùng `pdfinfo` và `pdftotext -layout` trích toàn văn ra bản thô nội bộ (không nộp).
- Kiểm chứng: 263/265 trang có từ 200 ký tự trở lên; 2 trang ít chữ là PDF 1 (191 ký tự, bìa) và PDF 265 (91 ký tự, dòng kết chương) — khớp số liệu INFO.md.
- Hai trang ít chữ đã render và xem ảnh trực tiếp: PDF 1 chỉ có tựa sách, tác giả và dịch giả; PDF 265 chỉ có dòng kết Adhyaya XXVIII. Không trang nào có chữ mà thiếu lớp chữ, nên không cần OCR cho nội dung sách.
- Chất lượng chữ: lớp chữ tiếng Anh đọc tốt, giữ được số sloka và bảng số phần lớn; lỗi chủ yếu là lỗi in/biên tập của sách (số sloka trùng hoặc thiếu, chính tả tên yoga dao động, số độ in dính ở PDF 101, vài câu cụt) chứ không phải lỗi trích chữ. Các chỗ này được ghi ở mục "Chưa chắc" của từng file ghi chú và trong `synthesis/MAU_THUAN.md`, không tự sửa thành nội dung đoán.
- Bảng dài (bảng Ashtakavarga, bảng quá cảnh, bảng tuổi thọ) chỉ được mô tả cấu trúc, cách tra và quy tắc rút ra, không chép cả bảng.

## Công cụ

- git, OpenSSH (clone/push qua ssh.github.com cổng 443 bằng deploy key riêng của muse02; khóa không nằm trong thư mục kết quả và không được in ra).
- poppler-utils: `pdfinfo`, `pdftotext`, `pdftoppm`.
- Python 3: tách trang/chương, kiểm tra cấu trúc ghi chú, đánh số QT liên tục, tạo MANIFEST.
- Đối chiếu Stage B dùng bản trích chữ nội bộ của BPHS Santhanam Vol. 1–2 và K.N. Rao *Timing Events Through Vimshottari Dasha* trong muse-inbox, cùng ghi chú J0003, J0005, J0007, J0010 trong repo `thebrainago/muse`; bản trích thô không được nộp.

## Cấu trúc sách theo mục lục (PDF 2)

1. Definitions (I); 2. Planets and their varieties (II); 3. Divisions of the zodiac (III); 4. Determination of the Shadbalas of planets (IV); 5. Profession and livelihood (V); 6. Yogas (VI); 7. Maha Rajayogas (VII); 8. Effects of the Sun and other planets in the 12 bhavas (VIII, mục lục in "12 hours" nghi sai); 9. Effects of Mesha and other signs as lagna (IX); 10. Kalatrabhava or the seventh house (X); 11. Horoscopes of women (XI); 12. Issues or children (XII); 13. Length of life (XIII); 14. Diseases, death, past and future births (XIV); 15. Method of studying the effects of the Bhavas (XV); 16. General effects of the 12 Bhavas (XVI); 17. Exit from the world (XVII); 18. Conjunctions of two planets (XVIII); 19. Dashas and their effects (XIX); 20. Dashas of the several bhava lords and their bhuktis (XX); 21. Sub-divisions of the dashas (XXI); 22. Kalachakra dasha etc (XXII); 23. Ashtakavarga (XXIII); 24. Ashtakavarga effects as stated in Horasara (XXIV); 25. Upagrahas (XXV); 26. Transits of planets (XXVI); 27. Ascetic yogas (XXVII); 28. Conclusion/Upasamhara (XXVIII).

Mỗi Adhyaya gồm các sloka đánh số kèm bản dịch và đôi khi chú thích của dịch giả; ghi chú tách lớp sloka chính khỏi lớp chú thích ở những chỗ hai lớp lệch nhau (ví dụ Rajayoga sloka 15, chương VII).
