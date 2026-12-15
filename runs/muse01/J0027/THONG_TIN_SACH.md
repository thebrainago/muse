# Thông tin sách — J0027

- Tên: 神奇之门 — 奇门遁甲入门教程 (Thần Kỳ Chi Môn — Kỳ Môn Độn Giáp nhập môn giáo trình).
- Tác giả: 张志春 (Trương Chí Xuân). Xuất bản Hoa Sơn văn nghệ, tháng 4/1999 lần đầu, 350 nghìn chữ, ISBN 7-80611-732-6 (PDF 4).
- Nguồn muse-inbox: `books/ky-mon-than-ky-chi-mon/` commit d69e7d2 khi bắt đầu; nguồn gốc INFO.md Scribd 613779447 chủ việc tải 2026-12-15, job không dùng Scribd/đăng nhập.
- Toàn sách 460 trang PDF scan giản thể, không lớp chữ. Phạm vi phần 1/4 PDF 1–120: tiền mặt/mục lục/tựa, Thượng biên Ch1–7, Trung biên Ch1–3 và đầu Ch4. Trang chính văn in ≈ PDF − 20; in 38–40 không thấy trong bản quét.
- SHA-256: `507852339d4205bee3ab7f9b009888e77c551bfb1ff0c627d0a07a7b01c4a96f`, khớp INFO.md.
- Bản quyền: học cá nhân repo riêng tư; chỉ nộp ghi chú tự viết.

## Cách lấy chữ

- Render 120 trang 300 dpi thang xám, OCR tesseract 5.3.4 `--psm 4` đủ 120/120, tổng 183.162 ký tự.
- Sai lệch ngôn ngữ ghi rõ: mẫu đề ghi eng+chi_tra và cấm chi_sim, nhưng sách giản thể và INFO.md hướng dẫn chi_sim. Đã thử trang PDF 10: chi_sim đọc được văn xuôi, eng+chi_tra ra rác Latin. OCR chính dùng `-l chi_sim` theo ngôn ngữ sách/INFO.md. Không dùng vie.
- Bảng/sơ đồ/cục đối chiếu ảnh trang điểm quyết (mục lục PDF 16–19, cục Đinh Sửu PDF 70, cửu tinh PDF 103, ca quyết/cục mẫu PDF 108, 111). Bảng vỡ chỉ ghi cấu trúc.
- Chất lượng: văn xuôi khá, tên riêng/can chi/sao môn thần gần hình còn lỗi OCR; mục Chưa chắc từng file.

Công cụ: git/OpenSSH deploy key qua CONNECT proxy, poppler, tesseract trích gói cache + chi_sim traineddata, Python QT/INDEX/MANIFEST. Đối chiếu J0003/J0010/J0011.
