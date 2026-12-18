# J0173 — Tổng hợp đối chiếu yêu cầu

| # | Yêu cầu trong đề | Đã làm | File |
|---|---|---|---|
| 1 | JSON schema Person/LifeEvent/SystemSignal/ConfluenceResult, draft 2020-12, đủ trường và enum nêu trong đề | Đủ trường; bổ sung trường tùy chọn `du_lieu_bo_sung`, `chi_tiet`, `trong_so_chuan_hoa` và đối tượng phụ cho cửa sổ thời gian/mâu thuẫn | `schema/event.schema.json` |
| 2 | Trọng số theo hệ và loại sự kiện, chuẩn hóa tổng = 1 trên hệ đủ dữ kiện; thưởng ≥ 2 hệ cùng hướng, phạt mâu thuẫn; trọng số mặc định là giả định thiết kế; cơ chế cập nhật từ dữ liệu có nhãn | Đủ; thêm hệ số tin cậy giờ sinh; hồi quy logistic L2 tự viết, chưa hiệu chuẩn thật | `weights.json`, `KIEN_TRUC.md`, `confluence_engine.py` |
| 3 | Phân loại 4 loại mâu thuẫn và quy tắc phân xử định sẵn, không ép kết luận | Đủ, kèm ví dụ từ demo | `MAU_THUAN.md`, `confluence_engine.py` |
| 4 | Ba adapter giao diện chung; không có engine sẵn thì cài quy tắc tối thiểu tự viết và ghi giới hạn | 17 luật tự viết (MP01-MP07, TV01-TV05, HD01-HD05); giới hạn trong docstring từng adapter | `adapters/` |
| 5 | Engine đọc Person/LifeEvent, gọi 3 adapter, áp trọng số và mâu thuẫn, xuất ConfluenceResult hợp lệ; CLI đúng dạng lệnh; kiểm hợp lệ bằng jsonschema hoặc bộ kiểm tự viết | Đủ cả hai đường kiểm hợp lệ; CLI trả mã 2 khi đầu vào sai | `confluence_engine.py` |
| 6 | Unit tests: schema, chuẩn hóa, 3 hệ đồng thuận, 2-1, đối nghịch, thiếu dữ kiện, từng loại mâu thuẫn, tái lập, CLI end-to-end trên dữ liệu tự tạo | 31/31 test đạt | `tests/`, `TEST_REPORT.md` |
| 7 | Đánh giá minh họa tự tạo; có dữ liệu thật của nhân vật công khai trong môi trường thì chạy thêm | Chạy demo 8 sự kiện tự tạo; môi trường không có dữ liệu thật sẵn nên không chạy thêm, không bịa | `examples/`, `DEMO_KET_QUA.json`, `DEMO.md` |

## Quyết định thiết kế cần người duyệt biết

1. **Ngữ nghĩa `ung_ho`**: ủng hộ sự kiện xảy ra đúng `chieu_huong` đã ghi, không phải "tốt cho đương số". Nhờ vậy một sự kiện tiêu cực (ly hôn) vẫn chấm được và nhãn hiệu chuẩn định nghĩa rõ.
2. **`mau_thuan` là danh sách chi tiết**, không phải boolean, để người đọc thấy loại, hệ liên quan và đã phân xử hay chưa.
3. **`do_tin_cay_gio_sinh` là số 0..1** để dùng trực tiếp trong hệ số trọng số.
4. **Adapter Tử Vi dùng xấp xỉ tháng dương lịch** thay lịch âm và tự ghi "chưa chắc" trong mọi giải thích; đây là chỗ giữ giao diện, không phải lá số thật.
5. **Không đối chiếu cổ thư trong job này** nên không trích nguyên văn và không gán luật cho văn bản cụ thể (xem `NGUON.md`).

## Số liệu chính (do code tính/đếm)

- 17 luật adapter tự viết; 4 đối tượng schema chính; 9 loại sự kiện có trọng số riêng.
- 31/31 unit test đạt.
- Demo 8 sự kiện tự tạo: mức `trung_binh` 3, `thap` 4, `mau_thuan` 1, `cao` 0; điểm từ -0,2100 đến 0,5677.
- Phiên bản trọng số: `weights-0.1.0-gia-dinh`, trạng thái chưa hiệu chuẩn.
