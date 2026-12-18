# SUMMARY J0168 — muse05

| Mục | Kết quả |
|---|---|
| Tái lập J0156 | VERIFY OK, khớp mọi số |
| Lỗi engine thật | không phát hiện; test 32/32 |
| Ca đổi lá số fixed | 0/181 |
| Luật đạt cổng | 0/8, như J0156 |
| Nguyên nhân chính | n_test 42/9, fired<15, cổng không thể đạt |

- Công suất mô phỏng: precision thật 80%, coverage 20%, nền 0,5: n_test 42 công suất 0,5%, 200 → 90,4%.
- TV02 gần nhất 77,8% fired 9, Wilson_lo 0,453, q 0,520 vẫn không đạt.
- Mọi luật sửa chỉ exploratory trên test đã lộ; DE_XUAT_LUAT_V3 cho khung mới.
