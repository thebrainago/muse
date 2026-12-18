# NOTES — Ghi chú thực hiện (J0169)

- Trạng thái: hoàn thành toàn bộ đầu ra theo đề; `MANIFEST.json` ghi
  `status: done`, `alias: muse07` đúng như đề bài quy định.
- Cách tái lập (Python 3, không cần thư viện ngoài):
  1. `python3 code/build_rules.py` — sinh `rules.json`, `RULEBOOK.md`,
     `SUMMARY.md`, kiểm tra schema và in thống kê JSON.
  2. `python3 code/test_bazi_relations.py` — 18 unit test bảng can chi.
  3. `python3 code/apply_rules_demo.py` — sinh `DEMO_AP_DUNG.md` từ
     `rules.json` và 4 tứ trụ tự tạo trong code.
- `NGUON.md`, `SO_SANH_MANH_PHAI_TU_BINH.md`, `TONG_HOP.md`,
  `KHOANG_TRONG.md`, `NOTES.md` viết tay; mọi con số trong đó lấy từ
  đầu ra của ba script trên.
- Quy ước khóa máy: Tý = `Ty`, Tỵ = `Ty2` để tránh trùng; thập thần và
  hành dùng khóa không dấu (`chinh_tai`, `moc`...), hiển thị có dấu kèm
  chữ Hán trong `bazi_relations.py`.
- Không trích nguyên văn cổ thư, không dùng nguồn còn bản quyền, không
  bịa ca người thật: tứ trụ demo tự tạo và ghi rõ trong file demo.
