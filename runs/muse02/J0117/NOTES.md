# J0117 — NOTES

## Mốc đóng băng (theo đăng ký trước)

- Commit đăng ký trước (DANG_KY_TRUOC.md): `fea151fad538a593463409422ec5d08bf9e1f567` — push trước khi chọn mẫu chi tiết và trước mọi bước luận.
- Commit nhận định trước (NHAN_DINH_TRUOC.csv): `25c16b57f36123060829045e3c5eff56b93060dd` — push sau khi ba nhóm luận đoán mù và nhóm nhạy ngày sinh hoàn thành, trước khi nhóm đối chiếu mở tiểu sử.
- sha256 của NHAN_DINH_TRUOC.csv tại thời điểm đóng băng: `3a6ba57340308d2f5f045567795e60ee7a4caa95c949220d868a8fc09ab7e086` (228 dòng dữ liệu: 162 dòng chính NV01–NV27 × 6 mệnh đề + 66 dòng nhạy ngày sinh NVxxB/NV19C × 6 mệnh đề).
- Nhận định không sửa sau đóng băng. Mọi độ nhạy chạy trên nhận định đã đóng băng.

## Quyết định xử lý dữ kiện (ghi tại thời điểm chấm, theo đăng ký)

- F2 của NV10, NV11: tình trạng hôn nhân không xác định được sau ≥2 nguồn độc lập → KHONG_KIEM_DUOC, loại khỏi mẫu số F2 (mẫu số 25).
- U3 của 16 ca không xác định được năm sự kiện hôn nhân → KHONG_KIEM_DUOC; 2 ca chưa từng cưới (NV14, NV20) tính trượt theo đăng ký.
- Biến cố biên giới định nghĩa giữ trong chấm chính kèm cờ: NV14 rời Coimbatore 1939 (tuổi 42), NV15 di tản cưỡng bức 1947 (tuổi 34); biến cố mất mẹ 1941 của NV14 chỉ có một nguồn yếu, giữ kèm cờ. Độ nhạy loại cả ba: gộp 18/92, p = 0,159; U2 7/27, p = 0,007.
- Tử vong do tai nạn/bạo lực tính là biến cố ở tuổi mất (NV06 tử thương 1967, NV11 tai nạn 1986) theo đăng ký mục 4.2.
- Ngày sinh chính của NV21 lấy 1910-02-04 (Học viện Quân y qua meddom; khớp mốc 35 tuổi tháng 8/1945) thay vì 1914-01-01 (thông tin đại biểu Quốc hội) — MAU_THUAN chưa kết luận, phương án 1914 chạy độ nhạy (NV21B trượt cả 4 mệnh đề U).
- Ba cửa sổ U3 bắt đầu trước khung 15–60 (NV13, NV15, NV18) là sai lệch của người luận so với quy tắc chọn cửa sổ đã đăng ký; chấm nguyên trạng cửa sổ đã đóng băng.

## Quy ước tính toán

- Tuổi = năm sự kiện − năm sinh. Lá số: lunar_python, sect=1, tiết khí; cả 27 ca 3 trụ (giờ sinh mức d). NV18 sinh đúng ngày Tiểu thử 1906 — trụ tháng nhạy, ghi nhận tại NHAN_VAT.csv.
- Nền chéo: mọi cặp có thứ tự i≠j trong mẫu chấm được của từng loại. Hoán vị: 1000 lần, seed 20261217, p = (số lần ≥ quan sát + 1)/1001; phân vị 95% kiểm lại bằng chạy lại cùng seed — khớp 21,7%.
- Mã NV xáo trộn seed 20261217 từ thứ tự A1–A9, B1–B9, C1–C9.

## Kết quả chốt

Gộp U1–U4: 20/92 = 21,7%; nền chéo 15,8%; p = 0,0549 → không vượt nền theo tiêu chí đăng ký. U2 riêng: 33,3%, p = 0,003. U1: 7,4%, p = 0,94. Chi tiết: TY_LE.md, SO_SANH_J0084.md.
