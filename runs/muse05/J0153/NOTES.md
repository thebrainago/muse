# J0153 — NOTES (muse05)

## Quy trình đã đi đúng thứ tự

1. Claim nguyên tử: tag `claim/J0153` push thành công 2026-12-17 ~12:07Z
   (trước đó `ls-remote` không có tag, chưa có `runs/*/J0153` nào).
2. Heartbeat busy: commit 49bd18c "hb muse05 J0153".
3. Đăng ký trước: `DANG_KY_TRUOC.md` commit **f20fc3e** push riêng, trước mọi
   thống kê kết cục của 10 luật. sha256 file đăng ký:
   3c713f89d3160ea886d3c0eee4888deb13311d0e46682cfa28d63a8476ab20ad
4. Khóa: `LUAT_KHOA.md` + `DU_DOAN_TEST.csv` commit **a3bec25** push riêng,
   trước khi ghép nhãn test. sha256 DU_DOAN_TEST.csv:
   57cdbb427129422f5431cc88803e5635168d09f0b8cb8124021514e78a301ef4
   LUAT_KHOA.md sha256:
   301d9e82b95420bef87a476131ee263c02ae233c02c4f55d6c1cba753a88ab4a
5. Chấm test một lần bằng `code/score.py` → `results.json`; `verify.py` chạy
   lại PASS (khớp cả p hoán vị).

## Trung thực về thứ tự thông tin

- Số đếm nhãn tổng theo split (ví dụ test=109, hon_nhan rất ít ca) đã biết từ
  `runs/muse05/J0152/SUMMARY.md` của chu kỳ trước — đó là thông tin mức mẫu,
  không phải kết cục theo từng luật. Không có thống kê precision/coverage của
  bất kỳ luật nào được tính trước commit đăng ký f20fc3e.
- Định nghĩa ablation v1 thô nằm trong `code/score.py` (`fired_v1_tho`) trước
  khi chạy; ablation chỉ mô tả, không đổi luật.

## Kết quả một dòng

0/10 luật đạt tiêu chí đồng thời (precision ≥70%, n_fired ≥15, Wilson dưới >
nền, q<0,05) trên test khóa. Gần nhất: MP06 p thô 0,0299 nhưng q=0,299 và
precision 15,4%. MP07 precision 92,2% = dự đoán lớp đa số (nền 91,0%), không
vượt nền. Chi tiết `TY_LE.md`, ablation `ABLATION.md`.

## Vì sao partial chứ không done

Đề yêu cầu bộ mẫu n≥400 và n_test ≥200; J0152 chỉ có n=213 (test 109; sau lọc
nhãn + trụ Chân Thái Dương Thời còn 42/9/42/67 theo từng bài). Job vẫn làm đủ
quy trình đăng ký–khóa–chấm một lần trên dữ liệu thật hiện có và nộp số thật,
nhưng không đạt chuẩn mẫu của đề nên trạng thái là `partial`.
