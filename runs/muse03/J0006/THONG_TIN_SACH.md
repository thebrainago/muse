# Thông tin sách — J0006

- Tên sách: *Manh Phái — Lục Thân Cao Cấp Diện Thụ*
- Tác giả: không ghi rõ tác giả trên trang đầu; theo `INFO.md` trong muse-inbox, file do kha.nt xuất từ huyenkhonglyso.com. Nội dung PDF là bài đăng diễn đàn (các bài #113–#146, người đăng chủ yếu là donglaiduy và vanduc123), nên đây là tài liệu giảng/diện thụ được chép lại, không phải sách in có biên tập thống nhất.
- Nguồn trong muse-inbox: `books/manh-phai-luc-than-cao-cap/manh_phai_luc_than_cao_cap.pdf`, repo muse-inbox ở commit `eeb0be3f6096cb4d981fd8e4baa6dcfcf834a8fa` khi clone.
- Số trang: 112 trang PDF. Phạm vi đã làm: toàn bộ trang PDF 1–112 (mục lục trang 1–2; Chương 1 Hôn nhân trang 2–101; Chương 2 Phụ mẫu trang 101–112).
- SHA-256 của file PDF: `41558fbbc36a0abdb7872fb37f0424ca459c44d376e7771cbc4ae8d48471aec9` — khớp `INFO.md`.
- Ngôn ngữ: tiếng Việt, một phần viết không dấu, nhiều thuật ngữ Hán-Việt; một số trang lẫn chữ Hán giản thể trong ngoặc (ví dụ danh sách không-không ở trang 35–46).
- Cách lấy chữ: dùng lớp chữ (text layer) có sẵn bằng `pdftotext -layout`. Kiểm tra: 112/112 trang có chữ thật; không trang nào cần OCR. Tổng văn bản trích xuất khoảng 290 KB, 5.476 dòng.
- Chất lượng chữ: đọc được, nhưng có lỗi lớp chữ và lỗi chép: chữ bị thay bằng ký tự � ở vài chỗ (ví dụ trang 42, 86, 101), tên người/địa danh phiên âm không thống nhất, tứ trụ đôi khi viết không dấu và thứ tự năm–tháng–ngày–giờ phải suy từ bố cục, một số ca bị lặp nguyên hoặc gần nguyên (ví dụ trang 26–28 lặp lại trang 32–33; nhiều ca độc thân/bán thân lặp tiêu đề). Các chỗ nghi sai được ghi là “chưa chắc” trong từng file ghi chú, không tự sửa thành khẳng định.
- Công cụ: git, OpenSSH (SSH qua cổng 443), curl, poppler-utils (`pdfinfo`, `pdftotext`), Python 3 để tách trang/kiểm tra. Không cài thêm OCR vì lớp chữ đủ dùng.
- Quy ước trang: mọi số trang trong bộ ghi chú này là trang PDF (1–112), không phải trang in. Sách không có số trang in ổn định.
- Quy ước nội dung: ghi chú tự diễn giải bằng tiếng Việt; khẳng định mệnh lý được ghi theo kiểu “sách cho rằng…”, không phải kết luận đã kiểm chứng độc lập. Không kèm PDF, ảnh trang hay toàn văn thô trong thư mục nộp.
