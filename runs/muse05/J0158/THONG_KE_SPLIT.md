# THONG_KE_SPLIT — J0158 (khung n=213 của J0156, chia lại theo quy tắc J0158)

Tầng thực tế = `giau_lon` × `gioi_tinh` (các nhãn `lanh_dao`, `ly_hon`, `nghe_thuat` đều trống). Chia bằng `code/build_dataset.py`, seed `J0158-20261217`.

| split | giau_lon=1 | giau_lon=0 | giau_lon trống | tổng |
|---|---|---|---|---|
| train | 20 | 20 | 66 | 106 |
| test | 20 | 20 | 67 | 107 |
| tổng | 40 | 40 | 133 | 213 |

- Yêu cầu của đề (≥25 dương và ≥25 âm trong mỗi split, trên toàn mẫu ≥50/50 cho từng bài toán) **không đạt** với khung hiện có: mỗi bài toán chỉ có 40/40 cho `giau_lon`, test chỉ 20/20. Đây là một lý do nộp partial.
- Lá số tính được cho 181/213 ca có `utc_datetime`; 32 ca thiếu múi giờ liệt kê trong `excluded.csv`. Trên test, 40/40 ca có nhãn đều có lá số.
