# J0146 — Tỷ lệ mọi luật trên test + đường cong precision–coverage

Nền lớp đa số: toàn mẫu 50.0%, test 52.2%. Bảng dưới là mô tả sau khóa; chỉ luật khóa mới là kiểm chứng chính.

| Luật | Điều kiện | fired test | TP | precision test | coverage test | Wilson 95% |
|---|---|---:|---:|---:|---:|---|
| R01 | `tai_kho_mo` | 7 | 3 | 42.9% | 15.2% | [15.8%, 75.0%] |
| R02 | `tai_kho_co` | 16 | 6 | 37.5% | 34.8% | [18.5%, 61.4%] |
| R03 | `tai_kho_mo & tai_chu_vi` | 5 | 1 | 20.0% | 10.9% | [3.6%, 62.4%] |
| R04 | `tai_kho_mo & che_sach` | 4 | 2 | 50.0% | 8.7% | [15.0%, 85.0%] |
| R05 | `che_sach` | 21 | 10 | 47.6% | 45.7% | [28.3%, 67.6%] |
| R06 | `che_quan_thuc` | 29 | 13 | 44.8% | 63.0% | [28.4%, 62.5%] |
| R07 | `che_quan_ty` | 24 | 10 | 41.7% | 52.2% | [24.5%, 61.2%] |
| R08 | `tai_chu_vi & quan_chu_vi` | 9 | 4 | 44.4% | 19.6% | [18.9%, 73.3%] |
| R09 | `tai_chu_vi & che_sach` | 8 | 4 | 50.0% | 17.4% | [21.5%, 78.5%] |
| R10 **(khóa)** | `tai_ve_chu_hop` | 12 | 6 | 50.0% | 26.1% | [25.4%, 74.6%] |
| R11 | `duong_tai_chuoi` | 22 | 12 | 54.5% | 47.8% | [34.7%, 73.1%] |
| R12 | `tai_thuc & dang_manh` | 7 | 4 | 57.1% | 15.2% | [25.0%, 84.2%] |
| R13 | `tai_count >= 2` | 17 | 8 | 47.1% | 37.0% | [26.2%, 69.0%] |
| R14 | `tai_chu_vi & tai_thuc` | 12 | 5 | 41.7% | 26.1% | [19.3%, 68.0%] |
| R15 | `diem_giau >= 4` | 12 | 7 | 58.3% | 26.1% | [32.0%, 80.7%] |
| R16 | `diem_giau >= 3` | 22 | 12 | 54.5% | 47.8% | [34.7%, 73.1%] |
| R17 | `diem_giau >= 5` | 3 | 1 | 33.3% | 6.5% | [6.1%, 79.2%] |
| R18 | `tai_kho_mo & tai_ve_chu_hop & che_sach` | 2 | 1 | 50.0% | 4.3% | [9.5%, 90.5%] |
| R19 | `quan_chu_vi & che_quan_any` | 24 | 9 | 37.5% | 52.2% | [21.2%, 57.3%] |
| R20 | `tai_count>=1 & tai_hu=0 & che_sach` | 15 | 9 | 60.0% | 32.6% | [35.7%, 80.2%] |

## Đường cong precision–coverage theo diem_giau (test)

| Ngưỡng diem_giau ≥ | fired | TP | precision | coverage |
|---:|---:|---:|---:|---:|
| 0 | 46 | 22 | 47.8% | 100.0% |
| 1 | 43 | 20 | 46.5% | 93.5% |
| 2 | 34 | 16 | 47.1% | 73.9% |
| 3 | 22 | 12 | 54.5% | 47.8% |
| 4 | 12 | 7 | 58.3% | 26.1% |
| 5 | 3 | 1 | 33.3% | 6.5% |
| 6 | 0 | 0 | 0.0% | 0.0% |

Luật một đặc trưng đơn để so: R02 tai_kho_co, R05 che_sach, R13 tai_count>=2 (xem bảng trên). p hoán vị của quy trình chọn luật: 0.5617.
