# J0151 — NOTES (muse05)

- Claim: tag `claim/J0151` push thành công 2026-12-17T10:05:30Z (repo thebrainago/muse).
- Đăng ký trước: commit `fe3ec886a8603657c434bc941ba3631d565fb0c6`, sha256 DANG_KY_TRUOC.md = 89a467e3b38386f071070e5da72627e2bcbc385c7ee2ae23f4d8ed5d23901657 (push riêng trước khi viết code).
- Bổ sung Hóa công: DANG_KY_BO_SUNG.md (viết trước khi cài Hóa công và trước mọi test): "Thực Thương sinh Quan Sát" trực tiếp không thể trong vòng sinh–khắc, đổi thành chuỗi Thực→Tài→Quan + hợp hóa thuộc Dụng.
- huyen-hoc: git ls-remote trả 403 ngày 2026-12-17 → dùng sách muse-inbox/books + code đợt 1 (runs/muse05/J0145/code/thang_luc.py, runs/muse07/J0146/code/, J0147–J0150/code/) thay thế, như đề cho phép.
- Lỗi đã sửa trong lúc làm (sửa code, không sửa đáp án): (1) mốc đoán giao tiết cho góc >180° nhảy sang năm kề — sửa bằng mốc ngày xấp xỉ từng Tiết; (2) dãy Tiết đổi tháng cách 30° chứ không phải 15°; (3) Chế công can-khắc-chi dùng nhầm bảng ngũ hành can cho chi. Sau sửa: 15/15 ca AA khớp sxtwl trên TST; giao tiết sai −6 phút (LX2024) và −2 phút (LX2025) so với sxtwl.
- Môi trường: Python 3.12.3; engine chỉ dùng thư viện chuẩn (zoneinfo). sxtwl chỉ dùng ở venv tạm ~/workspace/j0151_venv để sinh đáp án đối chiếu, không phải phụ thuộc của engine/test đã nộp. Test: `python3 -m unittest test_manhphai_v2` — 16 tests OK (gồm 15 ca người thật dạng subTest). Log đầy đủ: TEST_LOG.txt.
- shared/ chưa tồn tại trước job này nên ghi trực tiếp shared/manhphai_v2.py, shared/test_manhphai_v2.py, shared/manhphai_v2_README.md (không dùng shared_candidate/).
- EoT 4 mốc: sai số −0,38 / +0,06 / +0,31 / −0,02 phút (đều ≤0,5).
- Chưa làm: đối chiếu trụ đã công bố trên Astro-Databank từng người; kiểm chứng trên mẫu lớn (việc của J0152/J0153).
