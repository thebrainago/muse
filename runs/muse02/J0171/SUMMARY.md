# SUMMARY — J0171: Hệ thống hóa quy tắc Tử Vi Đẩu Số từ cổ thư công cộng

Tổng số luật: **98** (mục tiêu ≥ 80). Kiểm định được bằng code: **90/98**. Đã đối chiếu bản văn: **94**; diễn giải kiến thức chung: **4**.

| Nhóm luật | Số luật |
|---|---|
| Chính tinh (`chinh_tinh`) | 22 |
| Phụ tinh (`phu_tinh`) | 16 |
| Tứ Hóa (`tu_hoa`) | 14 |
| Tam phương tứ chính (`tam_phuong`) | 8 |
| Cách cục (`cach_cuc`) | 16 |
| 12 cung (`cung`) | 12 |
| Hạn (`han`) | 10 |
| **Tổng** | **98** |

Kết quả chính:
- Code nền `tuvi_core.py` cài an Mệnh/Thân, định cục, an Tử Vi, 14 chính tinh, 14 phụ tinh, Tứ Hóa, tam phương tứ chính, đại hạn/tiểu hạn/lưu niên; unit test đạt 37/37 ca tự tính tay.
- Bảng Tứ Hóa theo Toàn Thư quyển hai kèm ghi chú biến thể can Mậu/Canh/Nhâm ở `BANG_TU_HOA.csv`.
- Demo 3 lá số tự tạo: A (Tử Phủ đồng cung) trúng 33 luật, B (Cơ Nguyệt Đồng Lương) trúng 30 luật, C (Sát Phá Tham + Hỏa Tham) trúng 30 luật.
- Nguồn: Toàn Thư, Thái Vi Phú, Cốt Tủy Phú và các thiên đi kèm, đối chiếu qua Wikisource và bản văn quyển một; Đẩu Số Tuyên Vi chưa tra trực tiếp (xem `KHOANG_TRONG.md`).

File đầu ra: `RULEBOOK.md`, `rules.json`, `BANG_TU_HOA.csv`, `NGUON.md`, `DEMO_AP_DUNG.md`, `code/tuvi_core.py`, `code/test_tuvi_core.py`, `code/build_rules.py`, `code/apply_rules_demo.py`, `SUMMARY.md`, `TONG_HOP.md`, `KHOANG_TRONG.md`, `NOTES.md`, `MANIFEST.json`.
