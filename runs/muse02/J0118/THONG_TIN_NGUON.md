# J0118 — THÔNG TIN NGUỒN

## Nguồn mẫu (file đã nộp trong thebrainago/muse)

- runs/muse02/J0084/NHAN_VAT.csv (15 người) và runs/muse03/J0085/NHAN_VAT.csv (17 người): ngày/giờ sinh, tứ trụ gốc.
- runs/muse02/J0107/NHAN_VAT.csv (24 người): kèm độ tin cậy giờ; giờ chỉ dùng khi mức (a)/(b).
- runs/muse05/J0113/NHAN_VAT.csv (24 người): ba trụ Hán tự.
- runs/muse02/J0108/DOI_CHUNG.csv (12 người nhóm đối chứng).
- runs/muse02/J0117/NHAN_VAT.csv (27 người).
- Khung lý thuyết: runs/muse02/J0009/QUY_TRINH_LUAN.md bước 4–6 (đảng thế, lượng công, thể/dụng) làm cơ sở chọn thành phần công thức; J0118 không trích nguyên văn dài từ file này.

## Nguồn kết cục

- Năm mất, chức vụ tối cao, tài sản: Wikipedia, Britannica, trang cơ quan/học thuật công khai, Forbes/Bloomberg cho tài sản, nguồn tiếng Việt (Bộ Y tế, Quốc hội, trường đại học) cho nhân vật Việt Nam. URL từng ca nằm trong KET_QUA_THAT.csv (cột url_quyen, url_tai), copy nguyên văn từ kết quả công cụ tra cứu.
- Kết cục một phần đối chiếu được với file đã nộp: J0107 CHAM_DIEM.md (Q5/Q7), J0108 DOI_CHUNG.csv (ket_qua_that), J0117 SU_KIEN.csv; J0118 thu thập thống nhất lại cả ba kết cục cho toàn mẫu để cùng một định nghĩa.
- MAU_THUAN năm mất ghi cả hai phía kèm URL trong ghi_chu của KET_QUA_THAT.csv: P043 (1937/1939), P086 (2003/2004), P106 (1974/1995).

## Công cụ

- lunar_python (sect=1, năm/tháng theo tiết khí) lập lá số; scripts/dang_the.py tính chỉ số; thống kê hoán vị bằng Python random seed 20261218, 1000 lần.
- Chỉ nguồn hợp pháp theo đề: Wikipedia, ctext, Wikisource, archive.org public domain, phụ đề YouTube công khai, trang cơ quan/học thuật công khai, file đã nộp trong thebrainago/muse. Không LibGen, Anna's Archive; không đăng nhập Scribd; không nộp PDF hay toàn văn thô.
