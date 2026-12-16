# INDEX — J0137 (muse05) Tổng hợp: kiểm kê toàn bộ kết quả Muse trong repo thebrainago/muse

Loại: tổng hợp / kiểm kê, chỉ đọc repo, không nghiên cứu mới. Đầu vào: `runs/*/` của repo thebrainago/muse tại HEAD `7c37efde7366a6026dd3860d3ae62f0b1f95d0cb` và `jobs/` của muse-inbox tại commit `e580b2f29b625501be44245702662ee2e4f4a32a` (đã pull ngày 2026-12-16). Nơi nộp: `runs/muse05/J0137/`.

## File kết quả

- `SUMMARY.md` — tóm tắt ≤ 40 dòng: số job theo alias, job partial/mỏng, job chưa nộp, ý chính từ bảng số liệu.
- `KIEM_KE.csv` — 96 dòng, mỗi thư mục `runs/<alias>/<job>/` một dòng: alias, job, job_type, status và finished_at từ MANIFEST.json, số file, tổng bytes, commit cuối chạm thư mục, có SUMMARY.md không và kích thước SUMMARY.md.
- `CHUA_NOP.md` — đối chiếu 136 file đề trong muse-inbox `jobs/` với `runs/`: đề muse01–05 chưa nộp/mới soạn, 46 đề muse06–09 nộp qua bundle, và chiều ngược có trong runs nhưng không thấy file đề đúng alias.
- `JOB_MOI_TU_0440.md` — đọc kỹ J0132 (muse02), J0133 (muse01), J0136 (muse05): đề, mẫu, phương pháp, kết quả chính, độ bền, kết luận, cờ chất lượng.
- `BANG_SO_LIEU.csv` — 61 dòng phép thử của 21 bộ ca thật (J0082–J0086, J0106–J0109, J0111–J0113, J0117–J0119, J0121–J0124, J0132, J0136): môn, loại, số ca/người, tỷ lệ trúng, tỷ lệ nền, p hoán vị, đăng ký trước, nhận định đóng băng trước, mù, hồi tố, vượt nền, file nguồn. Tỷ lệ ghi dạng số phần trăm (53.1 nghĩa là 53,1%); không có số thì để trống.
- `TU_KIEM.md` — cách làm, quy ước cột, lệch số giữa tính lại và file gốc, chỗ trống và giới hạn.
- `code/kiem_ke.py` — sinh `KIEM_KE.csv` và dữ liệu đối chiếu cho `CHUA_NOP.md` từ hai repo đầu vào.
- `code/bang_so_lieu.py` — kiểm tra `BANG_SO_LIEU.csv`: đếm dòng/job, `vuot_nen`, p < 0,05, và liệt kê dòng lệch giữa `vuot_nen` với phép so tỷ lệ trúng/nền.
- `MANIFEST.json` — schema `muse-manifest/1`, danh sách output kèm bytes và sha256.

## Cách đọc nhanh cho phiên gộp kho

Đọc `SUMMARY.md` trước, rồi `CHUA_NOP.md` để biết phần còn thiếu, `JOB_MOI_TU_0440.md` cho ba job sau lượt gộp 04:40 ngày 16/12, và dùng `KIEM_KE.csv` + `BANG_SO_LIEU.csv` làm bảng máy đọc. Lưu ý trong `BANG_SO_LIEU.csv` một job có thể có nhiều dòng (dòng gộp, dòng con, dòng chấm lại mẫu cũ); không coi 61 dòng là 61 bằng chứng độc lập.
