# J0019 — Thông tin sách

- Tên sách: *Brihat Parashar Hora Shastram* (Brihat Parasara Hora Sastra), Vol. 2.
- Tác giả: Maharshi Parashara; bản dịch và chú giải ghi tên R. Santhanam ở trang tựa (PDF 1). Lời tựa tập 2 (PDF 15, ký 21-12-87) cho biết bản dịch tập 2 do Gouri Shankar Kapoor thực hiện; ghi chú phân biệt hai lớp này khi cần.
- Nguồn trong muse-inbox: `books/chiem-tinh-bphs-santhanam-vol2/` tại commit `d69e7d281f06618fbd2aa6804b19dcf0632a273c` của `thebrainago/muse-inbox`.
- Nguồn gốc theo INFO.md: Scribd document 623154606, chủ việc tải ngày 2026-12-15; sách có bản quyền, chỉ dùng học cá nhân trong repo riêng tư. Job này không dùng tài khoản Scribd và không đưa file sách hay toàn văn lên repo công khai.
- Số trang: 553 trang PDF. **Phạm vi job này: trang PDF 1–111 (phần 1/5)**; trang in = trang PDF + 489 ở thân sách (mục lục có thứ tự trang in đảo ở PDF 3–5, xem MAU_THUAN).
- Phạm vi đã làm: PDF 1 trang tựa, PDF 2–14 mục lục, PDF 15 lời tựa, PDF 16–86 chương 46 (Dasas of Planets), PDF 87–100 chương 47 (Effects of Dasas), PDF 101–105 chương 48 (dasa của chúa các nhà), PDF 106–111 đầu chương 49 (Effects of the Kalachakra Dasa; chương 49 tiếp tục ngoài phạm vi, chỉ xem đầu PDF 112 để khép đoạn Ma Kết).
- SHA-256 file sách: `a58075b74372b0dda9ab91c301abe1158b0d490d0762301f7e949d9568187ad7` (khớp INFO.md).
- Kích thước: 13.057.406 byte; khổ trang 348,96 × 547,44 pt; tạo bằng LuraTech PDF Compressor / LuraDocument PDF (pdfinfo).

## Cách lấy chữ

- Lớp chữ có sẵn là **OCR cũ nhiều lỗi** (INFO.md: trung vị 969 ký tự/trang; dính chữ, sai ký tự, kệ Devanagari bị đọc thành ký tự Latin). Theo đề, lớp chữ cũ chỉ dùng dò mục lục/tiêu đề; chữ chính lấy bằng **OCR lại toàn bộ trang PDF 1–111**.
- Quy trình OCR lại: render `pdftoppm -r 300 -gray` trang PDF 1–112; nhị phân hóa Otsu từng trang để khử đốm quét (bản xám gốc giữ lại để đối chiếu ảnh); OCR bằng tesseract 5.3.4 `-l eng+chi_tra --psm 4` (OMP_THREAD_LIMIT=1). Kết quả OCR: 111 file chữ, tổng 150.252 byte. Trang PDF 112 chỉ render để khép đoạn bị cắt, không bóc tách.
- Chất lượng: chữ tiếng Anh thân sách đọc được; bảng lớn (bảng Proportional Parts PDF 22–23, bảng Kalachakra PDF 50–51, các bảng minh họa PDF 69–86) bị OCR làm hỏng cấu trúc nên mọi số liệu bảng và ví dụ tính toán được đọc và kiểm chứng từ ảnh trang 200 dpi. Kệ Devanagari không nằm trong bộ ngôn ngữ OCR của đề (eng+chi_tra) nên kệ được đọc từ ảnh trang và chỉ tóm tắt theo bản dịch của sách kèm số kệ; chỗ bản dịch lệch kệ Phạn được ghi ở mục Chưa chắc và MAU_THUAN.
- Kiểm chứng số học: các ví dụ tính số dư dasa được tính lại độc lập; nhiều số trung gian in trong sách lệch với phép tính đúng trong khi kết quả cuối khớp (lỗi in nội tại), đã ghi từng chỗ trong ghi chú, không tự sửa thành số đoán.

## Công cụ

- git, OpenSSH (clone/push qua ssh.github.com cổng 443 bằng deploy key riêng của muse02; khóa không nằm trong thư mục kết quả và không được in ra).
- poppler-utils: `pdfinfo`, `pdftotext`, `pdftoppm`.
- tesseract-ocr 5.3.4 + eng + chi_tra (cài bằng apt; mirror cogentco treo nên dùng mirror azure — ghi ở NOTES.md).
- Python 3 + Pillow/NumPy: nhị phân hóa Otsu, tách trang/chương, kiểm tra QT, tạo MANIFEST.
- Đối chiếu Stage B dùng ghi chú J0013 (Phaladeepika), J0015/J0018 (BPHS Vol.1) trong repo `thebrainago/muse` và bản trích chữ nội bộ sách K.N. Rao trong muse-inbox; bản trích thô không được nộp.

## Cấu trúc phạm vi theo mục lục (PDF 2–14)

1. Preface (PDF 15).
2. Ch.46 Dasas (Periods) of Planets (trang in 505; PDF 16–86): Vimshottari, Astottari, Shodasottari, Panchottari, Satabdika, Chaturshitisa ma, Dwisaptatisama, Shastihayani, Shatvimsatisama, Kalachakra, Chara, Sthira, Kendra, Brahmgraha Mandook, Yogardha, Shoola, Drig, Rasi, Panchswara, Yogini, Naisargik, Pinda, Sandhya, Ashtavarga, Pachaka, Tara Dasa và các bảng minh họa.
3. Ch.47 Effects of Dasas (trang in 576; PDF 87–100): nguyên tắc chung và hiệu quả Vimshottari của chín hành tinh.
4. Ch.48 Distinctive Effects of the Nakshatra Dasa or the Dasas of the Lords of Various Houses (trang in 590; PDF 101–105).
5. Ch.49 Effects of the Kalachakra Dasa (trang in 595; PDF 106–111 trong phạm vi, tiếp tục ngoài phạm vi).

Các chương 50–96 (antardasa chi tiết, upagraha, remedies...) nằm ngoài phạm vi phần 1/5 của job này.
