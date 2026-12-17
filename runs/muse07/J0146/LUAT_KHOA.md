# J0146 — Luật khóa (chọn chỉ trên train)

- Luật khóa: **R10 — `tai_ve_chu_hop`**
- Quy tắc chọn: precision train cao nhất trong các luật bắn ≥ 5 trên train; hòa thì coverage cao hơn, rồi số hiệu nhỏ hơn.
- Train: n=34, fired=9, precision=77.8%, coverage=26.5%.
- Số luật đã thử: 20 (R01–R20 trong DANG_KY_TRUOC.md). Không dò thêm ngoài danh sách đăng ký.
- File này và DU_DOAN_TEST.csv được ghi + hash vào NOTES.md trước khi chấm test. Không sửa luật sau khi thấy test.

## Toàn bộ luật trên train

| Luật | Điều kiện | fired train | precision train | coverage train |
|---|---|---:|---:|---:|
| R01 | `tai_kho_mo` | 3 | 66.7% | 8.8% |
| R02 | `tai_kho_co` | 12 | 50.0% | 35.3% |
| R03 | `tai_kho_mo & tai_chu_vi` | 2 | 50.0% | 5.9% |
| R04 | `tai_kho_mo & che_sach` | 1 | 0.0% | 2.9% |
| R05 | `che_sach` | 24 | 45.8% | 70.6% |
| R06 | `che_quan_thuc` | 24 | 54.2% | 70.6% |
| R07 | `che_quan_ty` | 27 | 51.9% | 79.4% |
| R08 | `tai_chu_vi & quan_chu_vi` | 7 | 42.9% | 20.6% |
| R09 | `tai_chu_vi & che_sach` | 12 | 33.3% | 35.3% |
| R10 | `tai_ve_chu_hop` | 9 | 77.8% | 26.5% |
| R11 | `duong_tai_chuoi` | 17 | 52.9% | 50.0% |
| R12 | `tai_thuc & dang_manh` | 8 | 62.5% | 23.5% |
| R13 | `tai_count >= 2` | 17 | 58.8% | 50.0% |
| R14 | `tai_chu_vi & tai_thuc` | 11 | 45.5% | 32.4% |
| R15 | `diem_giau >= 4` | 11 | 45.5% | 32.4% |
| R16 | `diem_giau >= 3` | 21 | 47.6% | 61.8% |
| R17 | `diem_giau >= 5` | 3 | 33.3% | 8.8% |
| R18 | `tai_kho_mo & tai_ve_chu_hop & che_sach` | 0 | 0.0% | 0.0% |
| R19 | `quan_chu_vi & che_quan_any` | 19 | 57.9% | 55.9% |
| R20 | `tai_count>=1 & tai_hu=0 & che_sach` | 17 | 47.1% | 50.0% |
