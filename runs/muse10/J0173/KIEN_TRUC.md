# J0173 — Kiến trúc hợp nhất đa hệ cho chấm điểm hội tụ

## Mục đích và giới hạn tuyên bố

Engine hợp nhất ba hệ — Manh Phái (盲派), Tử Vi Đẩu Số (紫微斗數), Human Design — thành một **điểm hội tụ (confluence score)** trong [-1, 1] cho một sự kiện đời người. Đây là kiến trúc nghiên cứu: điểm số đo mức các hệ *cùng nghiêng về một hướng theo các luật đã cài*, không phải bằng chứng hệ nào đúng và không phải xác suất sự kiện xảy ra. Trọng số mặc định là **giả định thiết kế, chưa được hiệu chuẩn** (ghi rõ trong `weights.json`, trường `trang_thai`).

## Luồng dữ liệu

```
persons.json ─┐
              ├─ kiểm hợp lệ theo schema/event.schema.json
events.json ──┘        │
                       ▼
        adapters/manh_phai.py ─┐
        adapters/tu_vi.py ─────┼─ signal(person, event) -> SystemSignal
        adapters/human_design.py┘        │
                                         ▼
              confluence_engine.compute_confluence()
              - chuẩn hóa trọng số trên hệ đủ dữ kiện
              - nhân hệ số tin cậy giờ sinh
              - thưởng đồng thuận / phạt mâu thuẫn
              - phân loại mâu thuẫn (MAU_THUAN.md)
                                         │
                                         ▼
                        ConfluenceResult (kiểm lại theo schema)
```

## Ngữ nghĩa tín hiệu (quyết định thiết kế cốt lõi)

- Mỗi adapter tính một *valence* nội bộ trong [-1, 1]: dương = tín hiệu thuận cho chủ đề sự kiện, âm = tín hiệu nghịch.
- `du_doan` so valence với `chieu_huong` đã ghi của sự kiện: `ung_ho` nghĩa là hệ ủng hộ sự kiện xảy ra **đúng chiều hướng đó** (kể cả khi chiều hướng là tiêu cực, ví dụ ly hôn), `phan_doi` là nghiêng ngược lại, `trung_lap` khi |valence| < 0,12 hoặc chiều hướng trung tính, `khong_du_du_kien` khi thiếu dữ kiện bắt buộc.
- Adapter không đọc `nguon`/`ghi_chu` và không biết kết quả thật ngoài chiều hướng giả thuyết, để tránh rò rỉ nhãn khi hiệu chuẩn (có unit test cho tính chất này).
- Gộp nhiều luật trong một hệ: luật mạnh nhất giữ nguyên, các luật còn lại cộng 30% (`aggregate_valence`), kẹp trong [-1, 1]; luật ngược dấu nhau được ghi thành mâu thuẫn trong cùng hệ thay vì bị triệt tiêu lặng lẽ.

## Schema (`schema/event.schema.json`, JSON Schema draft 2020-12)

Bốn đối tượng chính trong `$defs`: `Person`, `LifeEvent`, `SystemSignal`, `ConfluenceResult` (kèm hai đối tượng phụ `CuaSoThoiGian`, `MauThuan`). Điểm đáng chú ý:

- `gio_sinh`, `vi_do`, `kinh_do`, `thoi_gian_ket_thuc`, `ghi_chu` được phép `null` để biểu diễn thiếu dữ kiện thay vì bịa giá trị.
- `do_tin_cay_gio_sinh` là số 0..1 (0 = không biết giờ, 1 = có ghi chép chắc chắn).
- `Person.du_lieu_bo_sung` (tùy chọn) dành cho dữ kiện lá số do engine ngoài cung cấp trong tương lai.
- `ConfluenceResult.trong_so_chuan_hoa` (engine luôn xuất) cho thấy trọng số sau chuẩn hóa; `mau_thuan` là danh sách chi tiết, không phải cờ boolean.
- Kiểm hợp lệ bằng `jsonschema` nếu có; nếu không cài được, engine dùng bộ kiểm tối thiểu tự viết (thiếu trường, khoảng `do_manh`/`diem_hoi_tu`).

## Trọng số (`weights.json`, phiên bản `weights-0.1.0-gia-dinh`)

Trọng số theo loại sự kiện (mỗi hàng tổng = 1 trước khi nhân hệ số tin cậy giờ sinh):

| Loại sự kiện | Manh Phái | Tử Vi | Human Design |
|---|---:|---:|---:|
| tai_loc | 0,40 | 0,35 | 0,25 |
| su_nghiep | 0,35 | 0,35 | 0,30 |
| hon_nhan / ly_hon | 0,30 | 0,40 | 0,30 |
| suc_khoe | 0,35 | 0,35 | 0,30 |
| chuyen_noi_o | 0,35 | 0,30 | 0,35 |
| hoc_van | 0,30 | 0,40 | 0,30 |
| mat_nguoi_than | 0,40 | 0,35 | 0,25 |
| khac | 0,34 | 0,33 | 0,33 |

Lý do thiết kế (giả định, chưa đo): Tử Vi nặng hơn ở chủ đề có cung chuyên biệt rõ (Phu Thê, Quan Lộc); Manh Phái nặng hơn ở tài lộc/mất người thân theo truyền thống luận lưu niên xung/hợp; Human Design nặng hơn ở chuyển nơi ở vì các mốc chu kỳ gắn với đổi hướng đời sống.

Hệ số tin cậy giờ sinh nhân vào trọng số trước chuẩn hóa: hệ số = `nen + he_so × do_tin_cay_gio_sinh`, với Tử Vi (0,4 + 0,6×tin cậy) nhạy nhất, Manh Phái (0,5 + 0,5×tin cậy), Human Design (0,6 + 0,4×tin cậy). Sau đó chuẩn hóa tổng = 1 **trên các hệ đủ dữ kiện**; hệ báo `khong_du_du_kien` bị loại khỏi mẫu số.

## Công thức điểm hội tụ

```
raw    = Σ w_i · hướng_i · độ_mạnh_i      (hướng: ủng hộ +1, phản đối -1, trung lập 0)
thưởng = 0,10 · dấu phía đa số · (đa_số - 1)/(số_hệ_đủ - 1)   khi ≥ 2 hệ cùng hướng
phạt   = -0,10 · dấu(raw) · thiểu_số/(ủng_hộ + phản_đối)       khi có cả hai hướng
điểm   = kẹp(raw + thưởng + phạt, -1, 1)
```

Mức đồng thuận: `cao` khi ≥ 2 hệ cùng hướng, không hướng đối nghịch, |điểm| ≥ 0,45 và không mâu thuẫn thời điểm/nội bộ; `mau_thuan` khi có hướng đối nghịch chưa phân xử được và |raw| < 0,25; `trung_binh` khi đa số ≥ 2 hoặc mâu thuẫn 1-1 đã phân xử được; còn lại `thap` (kể cả không hệ nào đủ dữ kiện, điểm = 0).

## Adapter tối thiểu (17 luật tự viết: MP01-MP07, TV01-TV05, HD01-HD05)

- **Manh Phái** (`adapters/manh_phai.py`): quan hệ chi lưu niên với chi năm sinh (xung/hợp/trùng), trong đó tài lộc gặp xung đọc theo hướng xung khai khố tài (沖開庫) như ví dụ trong đề; đại vận xấp xỉ theo thập niên tuổi; sinh/khắc ngũ hành can. Thiếu giờ sinh: độ mạnh × 0,7. Chưa lập trụ tháng/ngày/giờ, chưa xét dụng thần, đảng thế hay tượng pháp chi tiết.
- **Tử Vi** (`adapters/tu_vi.py`): thiếu giờ sinh thì báo thiếu dữ kiện. Cung chủ đề (Tài Bạch, Quan Lộc, Phu Thê, Tật Ách, Thiên Di, Phụ Mẫu) ước lượng từ tháng dương lịch và chi giờ — **xấp xỉ thay lịch âm, chưa chắc, không phải lá số thật**; lưu Tứ Hóa (四化) theo can năm xét Hóa Lộc/Hóa Kỵ có chạm sao gắn chủ đề không; lưu niên hợp/xung/nhập cung chủ đề.
- **Human Design** (`adapters/human_design.py`): chỉ các mốc chu kỳ cơ bản nêu trong đề và chu kỳ thiên văn thông dụng — Thổ Tinh phản hồi khoảng 29 và 58-60 tuổi, Thiên Vương tinh đối khoảng 40-42, Khải Long phản hồi khoảng 50, Mộc Tinh phản hồi chu kỳ khoảng 11,86 năm. Thiếu giờ sinh thì báo thiếu dữ kiện; thiếu tọa độ độ mạnh × 0,8. Không tính bodygraph/cổng/kênh.

Mỗi adapter có thể thay bằng engine thật của hệ đó mà không đổi giao diện `signal(person, event) -> SystemSignal` và không đổi engine hợp nhất.

## Hiệu chuẩn trọng số (cơ chế, chưa thực hiện)

`calibrate_weights_logistic()` cài hồi quy logistic có regularization L2 bằng Python thuần: đặc trưng mỗi hệ là hướng × độ mạnh, nhãn là sự kiện có xảy ra đúng chiều hướng đã ghi hay không; trọng số đề xuất lấy từ softmax của hệ số hồi quy. Hàm từ chối dữ liệu một nhãn. Kết quả chỉ được gọi là "đã hiệu chuẩn" khi chạy trên dữ liệu có nhãn thật, đủ lớn, và ghi lại tập dữ liệu + tăng phiên bản trong `weights.json` (trường `hieu_chuan.da_hieu_chuan` hiện là `false`). Job này **không** tự nhận đã hiệu chuẩn.

## Tính tái lập

Engine không dùng số ngẫu nhiên, không đọc đồng hồ; cùng đầu vào cho cùng đầu ra (có unit test). CLI ghi JSON với khóa sắp xếp, `ensure_ascii=False`.
