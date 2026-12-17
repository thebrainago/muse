# J0146 — Tự kiểm

- Chạy lại: `python3 code/run_all.py` rồi `python3 code/verify.py`.
- verify.py kiểm: MAU/DAC_TRUNG/DU_DOAN_TEST không rỗng, số dòng khớp n/test, split khớp luật hash, precision/coverage/Wilson tính lại từ DU_DOAN_TEST + MAU khớp results.json, hash manifest khớp file trên đĩa (trừ MANIFEST.json tự thân), SUMMARY chứa các số chính.
- Kết quả verify ghi ở cuối báo cáo parent; script in PASS/FAIL từng mục.
