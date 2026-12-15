# J0028 — Thông tin sách

- Tên sách: 神奇之门 — 奇门遁甲入门教程 (Thần Kỳ Chi Môn — giáo trình nhập môn Kỳ Môn Độn Giáp), bản quét.
- Tác giả: 张志春 (Trương Chí Xuân).
- Nguồn trong muse-inbox: `books/ky-mon-than-ky-chi-mon/` tại commit `d69e7d281f06618fbd2aa6804b19dcf0632a273c` của `thebrainago/muse-inbox`.
- Nguồn gốc theo INFO.md: Scribd document 613779447, chủ việc tải ngày 2026-12-15; sách có bản quyền, chỉ dùng học cá nhân trong repo riêng tư. Job này không dùng tài khoản Scribd và không đưa file sách hay toàn văn lên repo công khai.
- Số trang: 460 trang PDF. **Phạm vi job này: trang PDF 121–240 (phần 2/4)**; trang in = trang PDF − 20. Trang PDF 120 và 241 chỉ xem để nối đoạn/ca bị cắt ở ranh giới, không bóc tách ngoài phạm vi.
- Phạm vi đã làm (trang in 101–220): đuôi phần tượng số nền (bát quái vạn vật loại tượng, thập thiên can, thập nhị địa chi và hình xung hại hợp, bát môn, cửu tinh, bát thần), chương 5 về khắc ứng và đoán cục (thập can khắc ứng, bát môn gia lâm, cách cục cát hung, phương pháp đoán cục và định ứng kỳ), trang chia hạ biên (PDF 183) và trang trắng (PDF 184), rồi hạ biên chương 1 bệnh tật (PDF 185–197), chương 2 hôn nhân (PDF 198–209), chương 3 thai sản (PDF 210–222), chương thi cử và chương công việc tới PDF 240 (ca công việc 5 bắt đầu ở PDF 241, ngoài phạm vi).
- SHA-256 file sách: `507852339d4205bee3ab7f9b009888e77c551bfb1ff0c627d0a07a7b01c4a96f` (khớp INFO.md).
- Kích thước: 9.565.933 byte; sách scan chữ Hán giản thể, không có lớp chữ (INFO.md: pdftotext trung vị 0 ký tự/trang).

## Cách lấy chữ

- Sách là **scan, không có lớp chữ**: render `pdftoppm -r 300 -gray` trang PDF 120–241, nhị phân hóa Otsu từng trang, OCR đủ 120 trang trong phạm vi bằng tesseract 5.3.4 `-l eng+chi_tra --psm 4` đúng đề (không dùng vie, không dùng chi_sim). Tổng chữ OCR 145.685 byte.
- Chất lượng: tesseract chi_tra trên chữ giản thể cho chữ đọc được một phần nhưng trộn dạng phồn thể và sai nhiều ở bảng cục; vì vậy chữ chính khi bóc tách là **đọc ảnh trang trực tiếp** (render 170 dpi), OCR chỉ dùng dò vị trí. Mọi bảng cục 3×3, số liệu và tên cách đều chép từ ảnh trang; chỗ chữ scan mờ được ghi ở mục Chưa chắc.
- Trang đặc biệt: PDF 183 là trang chia hạ biên, PDF 184 trắng (không có nội dung bóc tách); PDF 120 (trang in 100) chứa đầu phần bát quái loại tượng, chỉ dùng nối đoạn Càn/Khôn.

## Công cụ

- git, OpenSSH (clone/push qua ssh.github.com cổng 443 bằng deploy key riêng của muse02; khóa không nằm trong thư mục kết quả).
- poppler-utils: `pdfinfo`, `pdftoppm`.
- tesseract-ocr 5.3.4 + eng + chi_tra.
- Python 3 + Pillow/NumPy: nhị phân hóa Otsu, tách trang/chương, kiểm tra QT, tạo MANIFEST.
- Đối chiếu Stage B dùng ghi chú J0011 (Bí Cấp Đại Toàn), J0010 (28 tú) và J0003 trong repo `thebrainago/muse`; không nộp chữ thô.

## Cấu trúc phạm vi

1. Tượng số nền (tiếp từ phần 1): bát quái loại tượng, thiên can, địa chi, bát môn, cửu tinh, bát thần (PDF 121–141).
2. Chương 5: thập can khắc ứng, bát môn gia lâm, cách cục cát hung, đoán cục và ứng kỳ (PDF 142–182).
3. Hạ biên chương 1: dự trắc bệnh tật, 6 ca (PDF 185–197).
4. Hạ biên chương 2: dự trắc hôn nhân, 6 ca (PDF 198–209).
5. Hạ biên chương 3: dự trắc thai sản, 6 ca (PDF 210–222).
6. Chương thi cử (5 ca) và chương công việc (4 ca trong phạm vi) (PDF 223–240).
