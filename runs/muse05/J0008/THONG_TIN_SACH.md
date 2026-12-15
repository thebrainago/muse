# Thông tin sách — J0008

- Tên sách/tài liệu: 段建业 2022元月盲派 — 北京元月盲派高级班培训资料 (Ứng kỳ 应期, Tượng pháp 象法, Nghề nghiệp 职业, Tài quan 财官, Tai họa 灾难). Bìa PDF 1 ghi 盲派高级班培训资料（应期 象法 职业 财官 灾难）.
- Tác giả/chủ giảng: 段建业 (Đoàn Kiến Nghiệp), ghi ở PDF 2.
- Nguồn theo INFO.md trong muse-inbox: Scribd document 703898693, chủ việc tải ngày 2026-12-15. Job này không đăng nhập Scribd hay dịch vụ nào khác.
- Đầu vào: repo riêng tư `thebrainago/muse-inbox`, thư mục `books/manh-phai-2022-bac-kinh-cao-cap/`, commit inbox khi clone: `eeb0be3f6096cb4d981fd8e4baa6dcfcf834a8fa`.
- File sách: `manh_phai_2022_bac_kinh_cao_cap.pdf`, 219 trang PDF, 4.591.793 byte, A4.
- SHA-256: `06961ec8f576ae608df563e77b6fc65ac3c205dd0138abb4b0aff5bf58e95e34` — khớp INFO.md.
- Phạm vi đã làm: toàn bộ 219 trang PDF. PDF 1 bìa, PDF 2 trang tựa/giới thiệu lớp, PDF 3–4 mục lục, PDF 5–219 thân sách (chương cuối Học lịch kết thúc ở PDF 219). Số trang in trong sách = trang PDF − 1; mọi số trang trong ghi chú của job này là trang PDF.
- Ngôn ngữ: chữ Hán giản thể, thuật ngữ Manh Phái; ghi chú viết tiếng Việt, giữ thuật ngữ Hán trong ngoặc.
- Cách lấy chữ: lớp chữ text sẵn có bằng `pdfinfo` + `pdftotext -layout`. Không OCR toàn sách vì lớp chữ dùng được: 215/219 trang có ≥200 ký tự không khoảng trắng, trung vị 348 ký tự/trang, tổng khoảng 74.714 ký tự không khoảng trắng theo cách đếm của job. Trang ít chữ: PDF 2 (trang tựa), PDF 35 (bảng thiên văn/địa chi), PDF 166 (đầu chương bệnh tật); PDF 1 không có lớp chữ, đã render 100 dpi xem trực tiếp để xác nhận bìa. Không cần cài tesseract cho job này.
- Chất lượng chữ: lớp chữ thật, đọc được, nhưng có lỗi font khi trích (pdftotext báo thiếu language pack Adobe-GB1 và font AdobeSongStd-Light; một số ký tự trang trí thành ký tự lạ), lẫn watermark quảng cáo trên nhiều trang (đã bỏ qua), và dễ nhầm các cặp 已/己, 未/末, 午/牛 trong tứ trụ dính chữ. Chỗ nghi sai được ghi "chưa chắc" trong từng file notes, không đoán.
- Metadata PDF (không dùng làm căn cứ nội dung): Title ghi một tên lớp khác và Author ghi tên khác với trang tựa; CreationDate 2012, ModDate 2022. Đây là điểm chưa chắc về lịch sử file, ghi ở MAU_THUAN.md; nội dung ghi chú bám trang tựa/mục lục/thân sách.
- Công cụ: git + OpenSSH (SSH qua ssh.github.com:443), poppler-utils (pdfinfo, pdftotext, pdftoppm), Python 3.12.3 để tách trang và kiểm tra manifest.
- Bản quyền/giới hạn nộp: sách có bản quyền, chỉ dùng học cá nhân theo INFO.md. Job chỉ nộp ghi chú/tóm tắt tự viết vào `runs/muse05/J0008/` của repo công khai thebrainago/muse; không nộp PDF, ảnh trang, TXT toàn văn hay khóa.
