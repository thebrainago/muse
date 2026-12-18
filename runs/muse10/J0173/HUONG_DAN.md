# J0173 — Hướng dẫn sử dụng

## Chạy nhanh

```bash
cd J0173
python confluence_engine.py --persons examples/persons.json \
    --events examples/events.json --out results.json
python -m unittest discover -s tests -v
```

Yêu cầu: Python 3.10 trở lên. Thư viện `jsonschema` được dùng nếu có (`pip install jsonschema`); không có thì engine tự dùng bộ kiểm tối thiểu. Không cần mạng, không cần tài khoản.

## Định dạng đầu vào

`persons.json` và `events.json` nhận một trong hai dạng: danh sách trực tiếp, hoặc object có khóa `persons`/`events` chứa danh sách (như trong `examples/`). Từng đối tượng phải hợp lệ theo `schema/event.schema.json`:

- `Person`: `person_id`, `gioi_tinh` (nam|nu|khac|chua_ro), `ngay_sinh` (YYYY-MM-DD), `gio_sinh` (HH:MM hoặc null), `mui_gio`, `vi_do`/`kinh_do` (số hoặc null), `do_tin_cay_gio_sinh` (0..1).
- `LifeEvent`: `event_id`, `person_id`, `loai_su_kien` (tai_loc|su_nghiep|hon_nhan|ly_hon|suc_khoe|chuyen_noi_o|hoc_van|mat_nguoi_than|khac), `thoi_gian_bat_dau`, `thoi_gian_ket_thuc` (hoặc null), `do_phan_giai` (nam|thang|ngay), `chieu_huong` (tich_cuc|tieu_cuc|trung_tinh), `nguon`, `ghi_chu`.

`chieu_huong` là chiều hướng của giả thuyết sự kiện: điểm hội tụ dương nghĩa là các hệ ủng hộ sự kiện xảy ra đúng chiều hướng đó. Hãy ghi `nguon` thật cho từng sự kiện khi dùng dữ liệu thật; dữ liệu minh họa phải ghi rõ là tự tạo.

## Đầu ra

File kết quả là object `{"phien_ban_trong_so": ..., "results": [ConfluenceResult, ...]}` theo đúng thứ tự sự kiện đầu vào. Mỗi kết quả gồm điểm hội tụ, mức đồng thuận, tín hiệu từng hệ kèm luật kích hoạt và giải thích, danh sách mâu thuẫn chi tiết, trọng số đã chuẩn hóa. Dữ liệu đầu vào sai schema hoặc sự kiện gắn `person_id` không tồn tại: CLI in lỗi và trả mã 2, không ghi file kết quả dở dang.

## Tùy biến

- `--weights duong/dan/weights.json`: dùng bộ trọng số khác (giữ nguyên cấu trúc, tăng `phien_ban` khi thay đổi).
- `--schema duong/dan/event.schema.json`: dùng schema khác.
- Thay adapter: viết hàm `signal(person, event) -> SystemSignal` mới trong `adapters/` và đăng ký vào `ADAPTERS` trong `adapters/__init__.py`; engine hợp nhất không cần sửa.
- Hiệu chuẩn: gọi `confluence_engine.calibrate_weights_logistic(samples)` với dữ liệu có nhãn để nhận trọng số đề xuất; chỉ ghi vào `weights.json` sau khi ghi lại mô tả tập dữ liệu và tăng phiên bản.

## Cảnh báo diễn giải

Trọng số mặc định là giả định thiết kế chưa hiệu chuẩn; adapter là quy tắc tối thiểu tự viết, không phải lá số đầy đủ của bất kỳ hệ nào (xem `KHOANG_TRONG.md`). Điểm hội tụ không phải xác suất và không nên dùng làm căn cứ duy nhất cho quyết định đời người.
