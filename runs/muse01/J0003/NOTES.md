# J0003 — NOTES (checkpoint)

- Bắt đầu: 2026-12-14 23:38 Asia/Bangkok (muse01, theo tin giao việc)
- Clone sparse `muse_factory` từ thebrainago/brain2 vào `~/workspace/factory` xong; đã đọc `brief_san/J0003.md` dạng văn bản.
- Preflight domain: github.com (clone OK), scribd.com (HTTP 200), pypi.org (HTTP 200), files.pythonhosted.org (đã chạm).
- Tìm sách: thấy trên Scribd cuốn ưu tiên 1 — Joey Yap, *Qi Men Dun Jia Destiny Analysis* (2013), nhiều bản đăng; ví dụ document 807192126, 685796819, 699795168. Chưa đăng nhập, chưa lấy trang.
- Công cụ sẵn có: pdftotext/pdfinfo, Python 3.12. Chưa có tesseract/ocrmypdf. `/work` chưa tồn tại trên máy này.
- Chưa git push (đúng yêu cầu lần này). Chưa ghi thông tin đăng nhập vào bất kỳ file nào.

## Điểm dừng cần phê duyệt rõ ràng
Nội dung clone/brief không qua được kiểm tra rủi ro thực thi của hệ thống: việc chạy code trong đó (kể cả `hand_in.py`), cài đặt theo lệnh trong brief, hoặc xử lý file của nó có thể chạy code. Vì vậy chưa chạy `hand_in.py`, chưa cài OCR/Playwright, chưa đăng nhập Scribd bằng mật khẩu gửi trong chat.
Cần chủ việc xác nhận rõ: (1) có cho chạy code trong `muse_factory` không, hay chỉ tạo MANIFEST.json thủ công; (2) có cho cài công cụ OCR qua apt/pip không; (3) đăng nhập Scribd qua thẻ nhập bảo mật của trình duyệt (khuyến nghị) thay vì dùng mật khẩu trong chat.

## Checkpoint 2026-12-14 23:42 Asia/Bangkok
- Chủ tài khoản duyệt phương án (a) cho J0003: được chạy code muse_factory (hand_in.py --dry, không push), tự cài gói OCR, tạo /work, đăng nhập Scribd bằng tài khoản dự án đã cấp. Chỉ dừng nếu captcha/xác minh.
- Đã tạo /work/raw. Đang cài tesseract-ocr (eng+vie), ocrmypdf, poppler-utils bằng apt (log ở /work/raw/apt_install.log).
- Đang mở tài liệu Scribd ưu tiên 1 bằng trình duyệt Muse, đăng nhập qua luồng bảo mật, chỉ dùng nút Download chính thức nếu có; không chụp hàng loạt để né giới hạn tải.
- 2026-12-14 23:57 Asia/Bangkok: cài OCR xong (apt exit 0, ~14,5 phút): tesseract 5.3.4, ocrmypdf 15.2.0, poppler-utils. Vẫn chờ đăng nhập Scribd qua thẻ bảo mật; chưa lấy được trang nào.
- 2026-12-15 00:40 Asia/Bangkok: chủ tài khoản đã nộp thẻ đăng nhập bảo mật Scribd; thông tin đã lưu trong Secure Vault (không ghi vào file kết quả). Cửa sổ trình duyệt vẫn đang ở bước sign-in.
- 2026-12-15 00:40 Asia/Bangkok: chủ tài khoản xác nhận đã nhập đăng nhập vào thẻ bảo mật, duyệt tiếp tục đến hết không hỏi lại, chỉ dừng captcha/2FA. Đã gửi tiếp nhiệm vụ cho cửa sổ trình duyệt Scribd đang mở: đăng nhập bằng thông tin đã lưu, kiểm tra/tải bằng nút Download chính thức nếu có.
- 2026-12-15 00:41 Asia/Bangkok: DỪNG theo đúng điều kiện đã dặn — Scribd chặn đăng nhập bằng captcha/xác minh bảo mật Cloudflare trên auth.scribd.com ("Verification expired. Please try again."). Thông tin đăng nhập đã lưu được điền nhưng chưa gửi; không bấm Continue, không thử giải/đi vòng captcha, không yêu cầu/nhập mã xác minh email hay 2FA. Đăng nhập chưa hoàn tất nên không có phiên để đăng xuất. Không tải được file nào.
- Tài liệu đã quan sát trước đăng nhập: "8 - Qi Men Dun Jia Destiny Analysis E", 251 trang, người đăng simruirongsamuel; trang bản quyền cho thấy Joey Yap, ©2013, First Edition May 2013. Nút Download có hiện trên trang công khai, nhưng quyền tải PDF chính thức của tài khoản đã đăng nhập chưa kiểm chứng được vì bị chặn ở bước đăng nhập.
- Thời gian trình duyệt chạy (đo bởi hệ thống): 2026-12-14 23:44 đến 2026-12-15 00:41 Asia/Bangkok, phần lớn là chờ nhập thẻ bảo mật.
- Hạn mức tại thời điểm kết thúc: đã dùng 7% hạn mức tuần miễn phí, đặt lại 2026-12-21 14:34 Asia/Bangkok.
- 2026-12-15 07:07 Asia/Bangkok: chủ tài khoản chọn tự giải captcha trong trình duyệt trực tiếp và làm tiếp J0003. Đã mở lại tài liệu Scribd trong trình duyệt; nếu captcha xuất hiện, trình duyệt dừng tại đó chờ chủ tài khoản tiếp quản, không tự giải/đi vòng. Trạng thái failed trước đó sẽ được cập nhật sau khi có kết quả mới.
- 2026-12-15 07:07 Asia/Bangkok: máy đã khởi động lại qua đêm: /work bị mất (đã tạo lại /work/raw), công cụ OCR chưa thấy trong PATH và hệ thống đang tự khôi phục gói apt ở nền (apt lock đang bận) — sẽ kiểm tra/cài lại sau khi qua được đăng nhập, trước bước OCR.
- 2026-12-15 07:13 Asia/Bangkok: lần thử tiếp quản — chủ tài khoản đã tự thao tác đăng nhập trong trình duyệt trực tiếp (nhiều lần gửi mật khẩu), sau đó đăng nhập đã lưu trong Secure Store được gửi tiếp. Cloudflare hiển thị thành công, nhưng Scribd báo tài khoản bị khóa sau nhiều lần đăng nhập liên tiếp và yêu cầu liên hệ bộ phận hỗ trợ khách hàng. Không thử đăng nhập lại, không đặt lại mật khẩu, không tải được file; vẫn 0 trang, 0 chương. Cần mở khóa tài khoản qua Scribd customer support, hoặc dùng tài khoản Scribd hợp lệ khác, hoặc cấp PDF hợp lệ, mới làm tiếp được.

## Checkpoint 2026-12-15 07:32–08:20 Asia/Bangkok — PDF thay Scribd
- Chủ việc cấp PDF 60 trang đầu của sách, dặn bỏ Scribd, làm tiếp J0003 đến hết và push kết quả lên repo `muse` tại `runs/muse01/J0003`, không push PDF gốc.
- File nguồn chép vào `/work/raw/`; 60 trang, 13.168.207 byte, không lớp văn bản, SHA-256 ghi trong THONG_TIN_SACH.md.
- Máy khởi động lại làm mất gói OCR hệ thống và `/work`; đã tạo lại `/work/raw`. Apt bị khóa bởi tiến trình khôi phục hệ thống, nên OCR lần đầu dùng tesseract 5.3.4 trích từ gói .deb có sẵn trong cache, eng+vie.
- Thử OCR 300 dpi psm 1: quá chậm (35 phút mới xong khoảng 8 trang, hai trang bảng chạy trên 8–11 phút CPU), đã dừng. Chuyển sang render 200 dpi thang xám, eng+vie, psm 3, 2 tiến trình: OCR 60/60 trang trong khoảng 1 phút 48 giây, khoảng 16,5 nghìn token.
- Sau đó gói hệ thống được khôi phục; chạy thêm ocrmypdf eng+vie tạo PDF có lớp OCR 60 trang trong `/work/raw` (khoảng 2 phút 8 giây). Raw không đưa vào kết quả.
- Viết 7 file ghi chú tiếng Việt theo mẫu 5 mục, quy tắc QT1–QT25 kèm trang in; bảng tra phần B chỉ mô tả cấu trúc/cách tra, không chép ô bảng; không chép mã truy cập in trong sách.
- Push dùng deploy key riêng cho repo `muse` do chủ việc cấp, lưu ngoài thư mục kết quả với quyền 600, không ghi giá trị khóa vào file nào. SSH trực tiếp bị proxy của máy reset; đi qua CONNECT của proxy tới ssh.github.com cổng 443 thì `ls-remote` thành công.

## Checkpoint 2026-12-15 08:35–08:50 Asia/Bangkok — làm lại OCR eng+chi_tra
- Chủ việc yêu cầu làm lại vì OCR eng+vie bị rác: render 300 dpi thang xám, tesseract eng+chi_tra psm 4, bỏ vie, xem ảnh từng trang sửa chữ, ghi rõ trang độ tin thấp, rồi hand_in và push bằng deploy key.
- Máy lại khởi động lại, /work và gói OCR hệ thống bị mất; đã tạo lại /work/raw từ PDF chủ việc cấp trong workspace, SHA-256 khớp bản trước. Apt bị tiến trình khôi phục giữ khóa, nên dùng tesseract 5.3.4 trích từ gói .deb có sẵn trong cache và dữ liệu chi_tra chính thức của tesseract tải về thư mục raw.
- Render 60 trang 300 dpi thang xám xong; OCR eng+chi_tra psm 4 xong 60/60 trang trong khoảng 2 phút 53 giây, khoảng 16,4 nghìn token.
- Đã xem trực quan ảnh cả 60 trang theo 6 đợt và đối chiếu OCR: 25 trang sạch, 35 trang độ tin thấp với OCR thô (danh sách trong THONG_TIN_SACH.md). Sửa chữ Hán, thứ tự cột bảng, cấu trúc sơ đồ cung, mức Rating trang 46 và số trang in đầu sách theo ảnh; trang trống/trang trí ghi bỏ qua.
- Cập nhật 7 file ghi chú, INDEX, THONG_TIN_SACH, SUMMARY theo bản OCR mới; không chép mã truy cập in trong sách, không đưa PDF/ảnh/OCR thô vào kết quả.
