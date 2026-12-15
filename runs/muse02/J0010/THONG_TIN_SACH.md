# J0010 — Thông tin sách

- Tên sách: *Qi Men Dun Jia: 28 Constellations* (奇門遁甲 二十八星宿), thuộc bộ Chinese Metaphysics Reference Series (bìa trước, PDF 1).
- Tác giả: Joey Yap (Dato' Joey Yap, bìa sau PDF 254).
- Ấn bản: First Edition, tháng 10/2015; bản quyền © 2015 Joey Yap International Limited, Singapore (PDF 3).
- Nguồn trong muse-inbox: `books/ky-mon-28-constellations/` tại commit `b753b7ba0a0d2b04142eecef210cff7e21d29013` của `thebrainago/muse-inbox`.
- Nguồn gốc theo INFO.md: Scribd document 807192085, chủ việc tải ngày 2026-12-15; sách có bản quyền, chỉ dùng học cá nhân trong repo riêng tư. Job này không dùng tài khoản Scribd và không đưa file sách hay toàn văn lên repo công khai.
- Số trang: 254 trang PDF (trang in = trang PDF − 1; lời tựa bắt đầu PDF 6 / trang in 5).
- Phạm vi đã làm: toàn bộ 254 trang PDF — PDF 1 bìa trước, PDF 2 trang tựa, PDF 3–4 bản quyền/thuật ngữ, PDF 5 mục lục, PDF 6–18 lời tựa và nền tảng, PDF 19–73 Thanh Long phương Đông, PDF 74–133 Chu Tước phương Nam, PDF 134–193 Bạch Hổ phương Tây, PDF 194–253 Huyền Vũ phương Bắc, PDF 254 bìa sau.
- SHA-256 file sách: `5a80a1388b7be3987ffc4d636ad0f3268f0ab730ab068d6ba558685581d46a57` (khớp INFO.md).
- Kích thước: 65.234.476 byte; khổ trang 432 × 648 pt; PDF 1.6, không mã hóa; tạo bằng Adobe Illustrator CS3 / Adobe PDF Library 8.00 (pdfinfo).

## Cách lấy chữ

- Lớp chữ: **text**. Dùng `pdfinfo` và `pdftotext -layout` trích toàn văn ra bản thô nội bộ (không nộp).
- Kiểm chứng: đếm ký tự không khoảng trắng cho trung vị 1.089 ký tự/trang, 215/254 trang có ≥ 200 ký tự, 33 trang 20–199 ký tự, 6 trang < 20 ký tự, tổng khoảng 269.656 ký tự — khớp số liệu INFO.md.
- Sáu trang gần như không có chữ: PDF 19, 23, 77, 137, 197, 213. Đã render 300 dpi thang xám (`pdftoppm -r 300 -gray`), xem ảnh trực tiếp và OCR bằng tesseract 5.3.4 `-l eng+chi_tra --psm 4`: cả sáu trang là trang ngăn màu đặc, không có chữ, OCR cho kết quả rỗng. Không dùng `-l vie` và không dùng `chi_sim`, đúng yêu cầu đề.
- Trang có hình/sơ đồ được xem ảnh trực tiếp: bìa trước PDF 1 (tựa 奇門遁甲, 二十八星宿, hình rồng và bản đồ sao mờ) và lá số ví dụ PDF 17 (bàn Kỳ Môn mệnh 24/2/1955 19:30, chữ trong ô bàn lấy từ ảnh vì lớp chữ chỉ giữ lại các số đánh dấu 1–6).
- Chất lượng chữ: lớp chữ tiếng Anh đọc tốt; chữ Hán phồn thể trong thân sách trích được. Lỗi chủ yếu là lỗi biên tập của sách (rating lệch nội dung chương, sao quyết định lệch giữa bảng và chương, thần/tướng gán trùng, lỗi chính tả tên riêng) chứ không phải lỗi trích chữ; các chỗ này được ghi ở mục "Chưa chắc" của từng file ghi chú và trong `synthesis/MAU_THUAN.md`, không tự sửa thành nội dung đoán.
- Bảng sao dạng hình trong từng chương tú (sơ đồ vị trí sao đánh số) chỉ được mô tả cấu trúc và sao quyết định theo văn bản kèm theo, không số hóa tọa độ hình.

## Công cụ

- git, OpenSSH (clone/push qua ssh.github.com cổng 443 bằng deploy key riêng của muse02; khóa không nằm trong thư mục kết quả và không được in ra).
- poppler-utils: `pdfinfo`, `pdftotext`, `pdftoppm`.
- tesseract-ocr 5.3.4 + gói eng + chi_tra (cài bằng apt theo phê duyệt trước của chủ việc; chỉ dùng kiểm chứng sáu trang trống và đối chiếu bìa/lá số).
- Python 3: tách trang/chương, kiểm tra cấu trúc ghi chú, đánh số QT liên tục, tạo MANIFEST.
- Đối chiếu Stage B dùng ghi chú J0003, J0005, J0007 trong repo `thebrainago/muse` và bản trích chữ nội bộ của sách *Kỳ Môn Độn Giáp Bí Cấp Đại Toàn* trong muse-inbox; bản trích thô không được nộp.

## Cấu trúc sách theo mục lục (PDF 5)

1. Preface (PDF 6–7); Introduction and History (PDF 8); Chinese Star Charts (PDF 9); The 28 Constellations System (PDF 10–12); Mythology (PDF 13); The 28 Constellations in Chinese Metaphysics (PDF 14); Usage in Qi Men Dun Jia (PDF 15–16); How to Reference the Astrological Information (PDF 17–18).
2. Green Dragon of the East 東方蒼龍 (PDF 20–22) và bảy tú Horn, Neck, Foundation, House, Heart, Tail, Basket (PDF 24–73).
3. Red Phoenix of the South 南方朱雀 (PDF 74–76) và bảy tú Well, Ghost, Willow, Star, Bow, Wing, Carriage (PDF 78–133).
4. White Tiger of the West 西方白虎 (PDF 134–136) và bảy tú Astride, Mound, Stomach, Pleaides, Net, Beak, Orion (PDF 138–193).
5. Black Tortoise of the North 北方玄武 (PDF 194–196) và bảy tú Dipper, Ox, Weaving Maiden, Void, Danger, Room, Wall (PDF 198–253).

Mỗi chương tú theo cùng mẫu: trang tựa tú, General and Astronomical Information, Mythological Lore, Metaphysical Component, rồi Astrological Information gồm bảy chủ đề Destiny, Life Path, Personality, Career, Wealth, Health, Love and Marriage. Sách viết "Pleaides" thay cho Pleiades và dùng cả "Can" lẫn "Shen" cho Orion; ghi chú giữ nguyên dạng sách in kèm đánh dấu chưa chắc.
