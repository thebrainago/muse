# J0108 — Thông tin nguồn

## 1. Đầu vào

- J0084: runs/muse02/J0084/ (CA.md 75 nhận định luận đoán mù, CHAM_DIEM.md, NHAN_VAT.csv) tại commit c3e95a85a36573e59a479c5523ffb8422970ac87.
- J0085: runs/muse03/J0085/ (CA.md 17 ca, CHAM_DIEM.md 54 nhận định đã chấm) — luận hồi tố theo tự ghi của CA.md.
- J0009: runs/muse02/J0009/QUY_TRINH_LUAN.md làm khung quy tắc.
- J0107: runs/muse02/J0107/ tại commit 241b9c06c58c7f6c578b906b7f44eb902c98618f — bộ câu hỏi Q1–Q8 và nền so sánh.
- Đề bài: jobs/J0108_muse02.md trong muse-inbox @ 3eb93be.

## 2. Nguồn sự kiện

Bảng sự kiện 32 nhân vật lấy từ CHAM_DIEM.md J0084 và CA.md J0085, bổ sung tra cứu Britannica, Wikipedia kèm nguồn dẫn, thư viện tổng thống, bảo tàng và nguồn chuyên môn; URL từng trường ghi trong bảng sự kiện kèm CHAM_LAI.md. Nhóm đối chứng: nguồn ngày sinh trong DOI_CHUNG.csv (Viện Hàn lâm KH&CN Việt Nam, Bộ Y tế, Britannica, NASA, MacTutor...); sự kiện đời chấm theo tiểu sử có URL trong DOI_CHUNG.csv và ghi chú chấm.

## 3. Công cụ và quy ước

- Ánh xạ tuổi: tuổi = năm sự kiện − năm sinh (hiệu số năm), cửa sổ tuổi theo khoảng điều kiện phủ định gốc kiểm tra.
- Chấm máy bằng bảng sự kiện: mệnh đề đúng khi sự kiện khớp cửa sổ/mốc/nhóm của mệnh đề.
- Hoán vị: xáo trộn bộ mệnh đề giữa các nhân vật 1000 lần, seed 20261216; p = (số lần tỷ lệ hoán vị ≥ tỷ lệ thật + 1)/1001.
- Nền chéo từng loại câu: tỷ lệ mệnh đề đúng khi chấm trên mọi tiểu sử khác người trong mẫu.
- Lá số nhóm đối chứng: lunar_python sect=1; DC10 Noether 4 trụ (giờ 20:00 Rodden AA), còn lại 3 trụ; DC03 Hoàng Tụy dùng 17/12/1927 (VAST/phỏng vấn), DC09 Meitner dùng 17/11/1878 (sổ đăng ký), DC06 Nguyễn Văn Huyên dùng 1905 — phương án tranh cãi ghi trong DOI_CHUNG.csv và KHOANG_TRONG.md.
- Luận đoán mù đối chứng đóng băng 2026-12-16 02:07:35 +07 trước khi chấm.
