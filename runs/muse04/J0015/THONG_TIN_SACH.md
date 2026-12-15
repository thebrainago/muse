# Thông tin sách — J0015

- Tên sách: *Brihat Parashar Hora Shastram* (Brihat Parasara Hora Sastra), Vol. 1.
- Tác giả quy thuộc: Maharshi Parashara; dịch và chú giải tiếng Anh: R. Santhanam.
- Ngôn ngữ: tiếng Anh, kèm kệ chữ Phạn Devanagari.
- Nguồn trong muse-inbox: `books/chiem-tinh-bphs-santhanam-vol1/chiem_tinh_bphs_santhanam_vol1.pdf`; INFO.md ghi nguồn gốc Scribd document 953487099, tải bằng tài khoản của chủ việc ngày 2026-12-15. Sách có bản quyền, chỉ dùng học cá nhân; job này chỉ nộp ghi chú tự viết, không nộp PDF/ảnh trang/toàn văn thô.
- Số trang toàn sách: 482 trang PDF.
- Phạm vi job J0015: trang PDF 98-194 (97 trang), phần 2/5 của tập 1. Trang in ≈ trang PDF + 1. Nội dung: đuôi Chương 7 (Vimsopaka, nhóm nhà, significator), Chương 8 chiếu của cung, Chương 9 điều xấu khi sinh, Chương 10 giải trừ, Chương 11 luận các cung, Chương 12-23 hiệu quả cung 1-12, Chương 24 phần đầu (chủ cung 1, chủ cung 2, đầu chủ cung 3; chương còn tiếp ngoài phạm vi). Trang 97 và 195 chỉ xem để nối đoạn cắt ngang, không bóc tách ngoài phạm vi.
- SHA-256 file sách: `13609f1af89541e070c798b8c70c6bfd74a8b9a71a71388913bf898e9f9ddf3f` — khớp INFO.md.
- Commit muse-inbox khi lấy sách: `4b3f89bfc2d2305a44a8ab688e7bb83222a0e9fa`.

## Cách lấy chữ

- Lớp chữ sẵn có: có, nhưng là OCR cũ nhiều lỗi (dính chữ, sai ký tự; kệ Devanagari bị đọc thành ký tự Latin). Chỉ dùng lớp chữ để dò mục lục/tiêu đề và làm nền đối chiếu, không tin tuyệt đối.
- Render: `pdftoppm -r 300 -gray -f 98 -l 194` — đủ 97 trang.
- OCR lại: tesseract 5.3.4, `--psm 4`, cho đủ 97 trang PDF 98-194. Đề bài mẫu ghi `-l eng+chi_tra`; đã thử đúng tổ hợp đó trên các trang đầu nhưng chi_tra (chữ Hán phồn thể) khiến OCR không xong nổi trang đầu sau nhiều phút, trong khi sách không có chữ Hán mà là tiếng Anh + Devanagari. Vì vậy OCR chính dùng `-l eng` (khoảng 2 giây/trang, tổng 152.435 ký tự, trung vị 1.551 ký tự/trang; trang ít chữ nhất là PDF 130 với 583 ký tự vì chủ yếu là sơ đồ). Đây là sai lệch có chủ ý khỏi mẫu ngôn ngữ OCR, ghi rõ tại đây; không dùng `-l vie` hay `chi_sim`.
- Đối chiếu ảnh trang trực tiếp ở các chỗ nghi sai/số liệu/bảng/sơ đồ, gồm ví dụ Vimsopaka và lá số (PDF 97-98), bảng combustion (PDF 99), sơ đồ chiếu cung (PDF 106), sơ đồ bộ phận cơ thể theo decanate (PDF 129-131), số Nishka/tuổi cung 11 (PDF 184) và nhiều số tuổi trong Chương 16-21.
- Kệ Devanagari: không có bộ ngôn ngữ OCR tương ứng trong môi trường này và không đọc chắc từng âm từ ảnh ở mọi chỗ; nội dung dựa trên bản dịch Anh + Notes của Santhanam, phân biệt rõ hai lớp. Chỗ dị bản số liệu giữa bản dịch và Devanagari do chính dịch giả nêu được ghi ở mục 5 của notes và MAU_THUAN.md, đánh dấu chưa chắc.
- File thô (PDF, ảnh trang, OCR, lớp chữ) chỉ nằm ngoài thư mục nộp, không đưa lên repo công khai.

## Chất lượng và giới hạn

- Bản dịch Anh đọc được tốt sau OCR lại; lỗi còn lại chủ yếu ở tên riêng Phạn, số tuổi in mờ, bảng/sơ đồ và kệ Devanagari.
- Notes của dịch giả là lớp chú giải hiện đại, đôi khi dẫn sách khác hoặc ý kiến riêng; notes/synthesis tách lớp này khỏi sloka.
- Phạm vi chỉ là phần 2/5: các nền như cách lập lá số, shadbala đầy đủ, hệ dasa đầy đủ nằm ngoài PDF 98-194, nên một số tiêu chí mạnh/yếu và ứng kỳ trong đoạn này không tự đủ để áp dụng trọn vẹn.
