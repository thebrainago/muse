# J0153 — LUẬT KHÓA (nguyên văn như đăng ký trước)

Alias: muse05. File đăng ký: `DANG_KY_TRUOC.md` sha256=3c713f89d3160ea886d3c0eee4888deb13311d0e46682cfa28d63a8476ab20ad.
10 luật dưới đây không được thay đổi sau commit này. Bảng đầy đủ (phát biểu cổ
điển, nguồn sách, định nghĩa code) nằm trong `DANG_KY_TRUOC.md`; phần trích
nguyên văn phục vụ khóa:

| Mã | Bài toán | Hướng khi bắn | Điều kiện bắn (code) |
|---|---|---|---|
| MP01 | giau_lon | 1 | Tài Khố ở Chủ và đã mở |
| MP02 | giau_lon | 1 | Chủ chế Quan Sát (chính quan/thất sát) |
| MP03 | giau_lon | 0 | Có cướp tài (≠ nhật can) và n_che_chu==0 |
| MP04 | tho | 1 | Lộc nhật can hiện diện, không chi nào xung Lộc |
| MP05 | tho | 1 | Ấn Khố ở Chủ và đã mở |
| MP06 | tai_tieng | 1 | n_tan_che_chu >= 1 |
| MP07 | tai_tieng | 0 | n_che_chu >= 2 |
| MP08 | hon_nhan | 1 | n_hop_chu >= 1 |
| MP09 | hon_nhan | 0 | n_phan_cuc >= 1 |
| MP10 | giau_lon | 1 | n_hoa_thuc_sinh_tai_sinh_quan >= 1 |

Định nghĩa code đầy đủ: `code/rules.py` (`rule_fired`), dùng `shared/manhphai_v2.py`.
Dự đoán cho ca test nằm trong `DU_DOAN_TEST.csv` (cột `<MP>_fired` 1/0 và
`<MP>_pred` = nhãn dự đoán của luật đó cho bài toán của nó).
