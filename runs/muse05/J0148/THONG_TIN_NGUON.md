# THONG_TIN_NGUON J0148 — muse05

- Khung sinh AA/A: runs/muse02/J0142/KHUNG_MAU.csv (Astro-Databank, URL từng ca trong MAU.csv).
- Năm mất, nguyên nhân (P509), giới (P21): Wikidata API (wbsearchentities + wbgetentities), truy cập 2026-12-17; URL từng ca trong MAU.csv (cột url_wikidata). Bản thô: raw_wikidata.jsonl.
- Đợt 2 (ca thiếu P509): en.wikipedia.org API extracts (toàn văn), raw2.jsonl/raw3.jsonl; chỉ 4 ca có câu nguyên nhân rõ được dùng (UV005, UV043, UV049, UV052), ghi MANUAL-WIKIPEDIA trong MAU.csv.
- Code: code/lay_mau.py, code/lay_mau2.py, /tmp/fetch_full.py (bản sao trong code/), code/build_data.py, code/suckhoe.py, code/chon_luat.py, code/cham.py. Môi trường: venv ~/workspace/.venv-muse05 (sxtwl từ PyPI).
