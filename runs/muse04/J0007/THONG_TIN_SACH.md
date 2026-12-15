# Thông tin sách — J0007

- Tựa sách: 盲派中高级命理学讲义合订本 (Manh Phái trung cao cấp mệnh lý học giảng nghĩa hợp đính bản).
- Tác giả: 段建业 (Đoàn Kiến Nghiệp), theo INFO.md trong muse-inbox và trang bìa PDF 1.
- Nguồn trong muse-inbox: `books/manh-phai-trung-cao-cap-giang-nghia/` tại commit eeb0be3f6096cb4d981fd8e4baa6dcfcf834a8fa.
- Nguồn gốc ghi trong INFO.md: Scribd document 741863737, tải bằng tài khoản của chủ việc ngày 2026-12-15; job này không dùng Scribd hay đăng nhập nào khác.
- File sách: `manh_phai_trung_cao_cap_giang_nghia.pdf`, 156 trang PDF, 63.093.054 byte, A4, PDF 1.4, không mã hóa, có watermark theo INFO.md.
- SHA-256 file sách: `af9fa804c97cde2232c48aceea2d650f4766d971dd341e2b7951c8c56182c974`, khớp INFO.md.
- Ngôn ngữ: chữ Hán giản thể, kèm nhiều chú thích của người ghi; một số chữ phồn thể/thuật ngữ lẫn trong lớp chữ.
- Phạm vi đã làm: toàn bộ 156 trang. PDF 1 bìa; PDF 2–4 mục lục; PDF 5–156 thân sách gồm 14 chương: chính cục/phản cục, ứng kỳ, can chi loại tượng, thần sát, cung vị, thập thần, ứng dụng tượng, tài mệnh, quan mệnh, hôn nhân, học lịch, lao ngục, mệnh thuật dật văn, Triệu Vũ thực chiến.
- Lưu ý mục lục: mục lục PDF 2–4 chỉ liệt kê tới chương 12 và không khớp hoàn toàn thân sách cuối; ghi chú dùng tiêu đề chương và trang PDF thực tế trong thân sách.
- Cách lấy chữ: dùng lớp chữ sẵn có bằng `pdftotext -layout`. Không OCR trang nào vì INFO.md ghi text và kiểm tra cho thấy 155/156 trang có chữ thật; trang PDF 1 chỉ có tựa/tác giả. Tổng chữ trích khoảng 123 nghìn ký tự theo INFO.md.
- Chất lượng chữ: đủ đọc liên tục, nhưng có lỗi nhận dạng/chép tay, bảng cung vị và thập thần vỡ cột ở PDF 38 và 44–45, một số can chi bị chú thích sửa, dấu câu và số thứ tự mục không đều. Các chỗ nghi sai ghi ở mục “Chưa chắc” từng file notes.
- Công cụ: git, OpenSSH, curl, poppler-utils (`pdfinfo`, `pdftotext`), python3. Không cần cài thêm tesseract vì không OCR.
- Bản quyền/phạm vi nộp: sách có bản quyền, chỉ học cá nhân trong repo riêng tư theo INFO.md. Kết quả nộp chỉ là ghi chú/tóm tắt tự viết bằng tiếng Việt, không kèm PDF, ảnh trang hay toàn văn thô, không trích nguyên văn dài.
