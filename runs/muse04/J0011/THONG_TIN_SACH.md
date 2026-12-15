# Thông tin sách — J0011

- Tên sách: 《奇门遁甲秘笈大全》 (Kỳ Môn Độn Giáp Bí Cấp Đại Toàn).
- Quy thuộc tác giả: bìa sách ghi [汉] 诸葛武侯 (Gia Cát Vũ Hầu, đời Hán, tương truyền) soạn, [明] 刘伯温 (Lưu Bá Ôn, đời Minh) biên, 郑同 (Trịnh Đồng) hiệu đính, thuộc tùng thư 故宫藏本术数丛刊 (Cố Cung tàng bản thuật số tùng san), 华龄出版社 (Hoa Linh xuất bản xã) — đọc từ ảnh bìa trang PDF 1. Metadata PDF ghi tác giả "诸葛武候 & 刘伯温" (chữ 候/侯 khác nhau, ghi chưa chắc). Trang PDF 3 là giới thiệu Lưu Cơ (刘基, tự Bá Ôn). Quy thuộc này là truyền thống in ấn của bản sách, job này không kiểm chứng tác giả lịch sử.
- Nguồn trong muse-inbox: `books/ky-mon-bi-kip-dai-toan/ky_mon_bi_kip_dai_toan.pdf`, commit inbox b753b7ba0a0d2b04142eecef210cff7e21d29013. INFO.md ghi nguồn Scribd id 792036909, chủ việc tải ngày 2026-12-15; job này không dùng tài khoản Scribd.
- Số trang: 248 trang PDF; phạm vi đã làm: toàn bộ 248 trang (trang 1 bìa, 2-6 giới thiệu/tựa/tổng luận, 7-244 quyển 1-30, 245 dấu số hóa, 246 bìa sau, 247-248 mục lục).
- SHA-256 file sách: 6a8b35b039d361ae2ddff374b2e40c9a00904c5bd49786a1f5ed98740e25a101 — khớp INFO.md.
- Ngôn ngữ: chữ Hán (phồn thể lẫn giản thể/dị thể theo bản in và lớp chữ).
- Cách lấy chữ: lớp chữ có sẵn (text layer), trích bằng `pdftotext -layout`, tách từng trang PDF để ghi chú theo trang. Không OCR: trang gần như không có lớp chữ là 1 (bìa), 245 (dấu "爱看豆出品"), 246 (bìa sau) — đã render ảnh và xem trực tiếp, không có nội dung học thuật phải OCR. INFO.md ghi trung vị 479 ký tự/trang, 231/248 trang có từ 200 ký tự, tổng khoảng 117.886 ký tự.
- Chất lượng chữ: dùng được nhưng nhiều ký tự bộ thủ tách nét/dị thể trong lớp chữ (ví dụ dạng ⼲, ⾉, ⾣, ⺒, ⼰, ⼄ thay cho 乾, 艮, 酉, 巳, 己, 乙), một số câu khuyết chữ, bảng/sơ đồ mất bố cục khi trích text. Ghi chú chuẩn hóa thuật ngữ theo ngữ cảnh và ghi rõ chỗ nghi sai ở mục 5 từng file notes; không đoán bảng không đọc được.
- Cấu trúc: 30 quyển, từ Yên Ba Điếu Tẩu Ca, thập can khắc ứng, bát môn khắc ứng, cửu độn/tam trá ngũ giả, chiêm đoán theo chủ đề, Thiên Kim Quyết, ứng nghiệm sao trị thời, pháp thuật phụ trợ, chiếm gió/mây khí, Lục Đinh Lục Giáp phù, 72 cục Hoàng Thạch Công, tới địa bàn đồ và Kim Hàm Ngọc Kính tự.
- Công cụ: git, curl, poppler-utils (pdfinfo, pdftotext, pdftoppm), python3. File thô (PDF, text toàn văn, ảnh trang) chỉ nằm ngoài thư mục nộp; chỉ nộp ghi chú tự viết.
- Bản quyền: sách có bản quyền theo INFO.md; chỉ học cá nhân, không nộp PDF, ảnh trang hay toàn văn thô lên repo công khai.
