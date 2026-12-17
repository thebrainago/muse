# J0156 — NOTES (quy trình + mốc thời gian)

- 2026-12-17 13:11:06 UTC — Đã viết DANG_KY_TRUOC.md (8 luật TV01,TV02,TV03,TV05,TV06,TV07,TV08,TV10; TV04/TV09 loại vì không có nhãn lanh_dao) và code/laws.py chốt định nghĩa bằng code. sha256(DANG_KY_TRUOC.md) = 2a969a6d5434706c84e23a4637e368c814f88f446754975b1c4e272ea322ffad. Ghi mốc này TRƯỚC mọi phép tính kết cục/thống kê.
- Engine: code/tuvi_v2.py là bản sao nguyên văn ~/workspace/J0155/out/tuvi_v2.py (J0155, sha256 da7c7d77eb8792e2f48aaefd7292d10846ee07147960e25d54b486d84c547afc).
- Khung mẫu: ~/fleet/muse/shared/datasets/adb_master_400.csv (J0152, n=213, partial). Không thêm ca; lanh_dao để trống.
- 2026-12-17 13:11:12 UTC — KHÓA: sha256(LUAT_KHOA.md) = 7b21ea57cfafe4d138c9f55a0a2b9c66402986f4bea3e33a387d02c0df40fb93; sha256(DU_DOAN_TEST.csv) = c2ac30cf216464611df274b1164ce7124a50d791550188ffaa5de34071cd20c0. Ghi trước khi ghép nhãn test / chấm điểm.
- 2026-12-17 13:12:01 UTC — Đã chấm test đúng một lần bằng code/score.py (đọc DU_DOAN_TEST.csv đã khóa). Kết quả: 0/8 luật đạt cổng. verify.py: VERIFY OK. Trạng thái partial (n=213<400; lanh_dao không có nhãn; hon_nhan thiếu ca âm).
