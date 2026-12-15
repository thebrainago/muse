# J0117 — THONG_TIN_NGUON

## Đầu vào của đề

- File đề: `jobs/J0117_muse02.md` trong muse-inbox tại commit f2a473f.
- Đầu vào tham chiếu: `runs/muse02/J0084/`, `runs/muse02/J0108/` (chấm lại J0084: ứng kỳ 25/30 = 83,3%), `runs/muse02/J0107/`, `runs/muse05/J0113/`, `runs/muse02/J0009/` trên thebrainago/muse.
- Bộ 16 quy tắc Manh Phái: theo tóm tắt trong file đề J0117 (kho lý thuyết Manh Phái), dùng làm chuẩn luận cho cả ba nhóm luận đoán.

## Khung chọn mẫu (URL nguyên văn)

- Danh sách A: https://en.wikipedia.org/wiki/List_of_female_scientists_in_the_20th_century
- Danh sách B: https://en.wikipedia.org/wiki/List_of_chess_grandmasters
- Danh sách C: https://wiki.scholarship.edu.vn/Gi%C3%A1o_s%C6%B0_(Vi%E1%BB%87t_Nam) (mục "Lần phong đầu tiên" 1976; khung dự phòng vì tìm kiếm thể loại Wikipedia tiếng Việt không trả URL trang thể loại)

## Nguồn dữ kiện sinh và sự kiện

- Mỗi ca: URL ngày sinh trong NHAN_VAT.csv; URL sự kiện trong SU_KIEN.csv — tất cả copy nguyên văn từ kết quả công cụ tra cứu (Wikipedia, Britannica, trang đại học/học viện/cơ quan, cáo phó, FIDE/ChessBase/Chessgames cho kỳ thủ, VAST/VUSTA/trang trường và bệnh viện cho giáo sư Việt Nam).
- Nguồn chỉ dùng để xác định ngày sinh, nơi sinh, năm mất, sự kiện đời có năm; không nguồn nào được dùng để lập lá số ngoài ngày/giờ sinh đã kiểm chứng.
- Không dùng LibGen, Anna's Archive; không đăng nhập Scribd hay bất kỳ tài khoản nào.

## Công cụ tính toán

- Lập lá số: lunar_python (sect=1, năm/tháng theo tiết khí, đại vận theo âm dương can năm và giới). Tuổi = năm sự kiện − năm sinh.
- Thống kê: script tự viết (nền chéo mọi cặp i≠j; hoán vị 1000 lần seed 20261217; phân vị 95% kiểm lại bằng chạy lại cùng seed — khớp).
- Mã hóa mẫu: NV01–NV27 xáo trộn seed 20261217; mã nhạy ngày sinh NVxxB/NV19C.

## Mốc đóng băng

- Đăng ký trước: commit fea151fad538a593463409422ec5d08bf9e1f567.
- Nhận định trước: commit 25c16b57f36123060829045e3c5eff56b93060dd; sha256 NHAN_DINH_TRUOC.csv = 3a6ba57340308d2f5f045567795e60ee7a4caa95c949220d868a8fc09ab7e086.
