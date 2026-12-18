# Tái lập J0158 (J0170)

Chạy lại nguyên trạng `runs/muse05/J0158/verify.py` trong thư mục J0158
(lệnh `python3 verify.py`; file này tự chèn `code/` vào `sys.path` và đọc
`charts_features.csv` + `KET_QUA.json` cùng thư mục — chạy từ thư mục khác
sẽ lỗi đường dẫn tương đối, đó là giới hạn cách chạy, không phải lệch số).

Kết quả: **VERIFY OK** — khớp đúng mọi số `n`, `n_fired`, `hits`,
`precision`, `coverage`, `base`, `lift`, `wilson_lo/hi`, `fisher_p`,
`binom_p` của HD01/HD02/HD07 ở cả train và test so với `KET_QUA.json`
(sai số cho phép 1e-9), và do đó khớp `KET_QUA.csv`/`TY_LE.md`:

| Luật | split | n | fired | hits | precision | coverage | nền | Fisher p | perm p | q BH |
|---|---|---|---|---|---|---|---|---|---|---|
| HD01 | train | 40 | 14 | 4 | 0,286 | 0,350 | 0,500 | 0,9906 | — | — |
| HD01 | test | 40 | 14 | 7 | 0,500 | 0,350 | 0,500 | 0,6295 | 0,6310 | 0,6295 |
| HD02 | train | 40 | 5 | 0 | 0,000 | 0,125 | 0,500 | 1,0000 | — | — |
| HD02 | test | 40 | 6 | 4 | 0,667 | 0,150 | 0,500 | 0,3307 | 0,3298 | 0,4961 |
| HD07 | train | 40 | 32 | 17 | 0,531 | 0,800 | 0,500 | 0,3474 | — | — |
| HD07 | test | 40 | 26 | 16 | 0,615 | 0,650 | 0,500 | 0,0479 | 0,0477 | 0,1438 |

Kiểm bổ sung ở J0170: tính lại toàn bộ 181 lá số từ `dataset.csv`
(`utc_datetime`) bằng engine v2 gốc của J0157 và đối chiếu từng trường với
`charts_features.csv` đã lưu của J0158 — **0 trường lệch**. Vậy chuỗi
dataset → lá số → đặc trưng → thống kê của J0158 tái lập đúng hoàn toàn;
kết quả 0/3 không do lỗi tái lập hay lỗi ghi số.
