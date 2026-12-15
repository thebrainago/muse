# Thông tin sách — J0004

- Tên sách: 淵海子平 (Yuan Hai Zi Ping / Uyên Hải Tử Bình)
- Tác giả: 徐子平 (Từ Tử Bình, đời Tống) khởi soạn; bản lưu truyền gắn với 楊淙 (Dương Tông, đời Minh), theo INFO.md và trang tựa PDF 1.
- Nguồn trong muse-inbox: `books/yuanhai_ziping/` tại commit `eeb0be3f6096cb4d981fd8e4baa6dcfcf834a8fa` (đề yêu cầu 13dac15 hoặc mới hơn).
- Nguồn gốc theo INFO.md: Wikisource tiếng Trung, oldid 2593607; EPUB xuất bằng ws-export, PDF dựng lại từ EPUB bằng WeasyPrint, TXT trích từ EPUB.
- Số trang: 109 trang PDF (trang bản dựng lại chia, không phải trang in gốc). Phạm vi đã làm: toàn bộ PDF 1–109.
- Ngôn ngữ: chữ Hán phồn thể văn ngôn, lẫn một số tiêu đề/chữ giản thể.
- Giấy phép theo INFO.md: tác phẩm cổ public domain; trình bày Wikisource CC BY-SA 3.0/GFDL, học cá nhân. Kết quả nộp chỉ ghi chú tự viết, không kèm PDF/EPUB/TXT/toàn văn thô.
- SHA-256 PDF: `6ef2d69dd2b5bb88afb024f90a4d70771066a5a0b96971cda2972e98518e982e`, khớp INFO.md. TXT: `eccb23aae5549e6a2f81b506fe2ac1f1b5cd917fd5c70fe28a9cdf8d35a5d68e`, khớp INFO.md.
- Kích thước PDF: 1.242.959 byte, A4, PDF 1.7, không mã hóa, WeasyPrint 70.0.

## Cách lấy chữ

- Lớp chữ **text**: `pdfinfo`, `pdftotext -layout` trích toàn văn nội bộ (không nộp), trích từng trang gán số trang PDF.
- Không OCR: INFO.md ghi 109/109 trang có chữ thật, khoảng 46.400 chữ Hán, font nhúng; kiểm tra trích chữ khớp.
- Chất lượng: đọc liên tục được; hạn chế là bản Wikisource "chưa hoàn thành", "nguồn chưa rõ" (PDF 1), giản/phồn lẫn, ký tự hỏng, câu phú đa nghĩa. Chỗ nghi sai ghi mục "Chưa chắc" và `synthesis/MAU_THUAN.md`, không đoán.
- Cấu trúc: thập thần/tàng can/ngũ hành/nhật chủ/nguyệt lệnh/thái tuế/đại vận/bệnh/tính tình (1–7); thương quan/thực thần/tài/quan sát (8–15); quan thái quá/ấn/đảo thực/kiếp tài/dương nhận/cách đặc biệt (16–22); lục thân/nữ mệnh (23–32); Hỷ Kỵ/Kế Thiện/Khán mệnh nhập thức/Luận hưng vong (33–45); Luận mệnh tế pháp và các phú (46–60); Ngũ Hành Nguyên Lý Tiêu Tức/Kim Ngọc/Bích Uyên (61–75); Tạo Vi/Nhân Giám/Ái Tăng/Vạn Kim/Khế Yếu/Uyên Nguyên (76–89); Khoa Giáp/Độc Bộ/Ngũ Hành Sinh Khắc/Toát Yếu/Cách Cục Sinh Tử/kết sách (90–109).

## Công cụ

- git, OpenSSH qua ssh.github.com:443 bằng deploy key muse01, qua CONNECT proxy máy khi SSH thẳng bị reset; khóa ngoài thư mục kết quả, chmod 600, không in, không vào commit.
- poppler-utils `pdfinfo`, `pdftotext`; Python 3.12.3 tách trang, đánh số QT, INDEX, MANIFEST.
- Đối chiếu Stage B: ghi chú J0003, J0005, J0007 trong repo `thebrainago/muse`.
