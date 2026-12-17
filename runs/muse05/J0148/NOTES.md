# NOTES J0148 — muse05

- Claim: tag claim/J0148 của muse05 push thành công lên repo muse. Heartbeat busy commit 472be3a.
- Đăng ký trước: commit 96eaaec, sha256 DANG_KY_TRUOC.md = 6c9d704e218cd11a012a24b3c98c4393565e381d779b65f326a85fecaa207d6b (push riêng trước thu thập nhãn).
- Thu thập: Wikidata P570/P509/P21 cho 134 ca (raw_wikidata.jsonl); đợt 2 toàn văn Wikipedia cho 81 ca thiếu P509 (raw2/raw3.jsonl), chỉ 4 ca có câu nguyên nhân rõ được bổ sung thủ công có ghi nguồn.
- Khóa luật: commit 20ab197; sha256 LUAT_KHOA.md = 781137de9e1a425f1534f6816718795decbea96cfe178f25ebc3d7080b7f70b0, DU_DOAN_TEST.csv = 617cb15849e4b84425a8009ee02354de6a08c16020d0c8827f7366b4f06077b7. R01 khóa theo tie-break vì train không có năm sự kiện.
- Chấm test bằng code/cham.py (results.json): precision 0,0% (bắn 17/665, trúng 0/5), nền 0,75%, p = 1,000.
- Partial vì n = 29 < 60 và nhãn 1 = 5 < 30 theo đăng ký. Đã làm đủ A + B + chấm test trên số có được.
