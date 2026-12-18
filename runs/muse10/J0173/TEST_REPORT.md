# J0173 — Báo cáo unit test

Lệnh chạy: `python -m unittest discover -s tests -v` (Python 3.12, thư viện `jsonschema` 4.10.3 có sẵn trong môi trường).

**Kết quả: 31/31 test đạt, 0 lỗi** (thời gian chạy khoảng 0,5 giây theo đầu ra unittest).

## Phạm vi bao phủ theo nhóm

| Nhóm | Số test | Nội dung |
|---|---:|---|
| TestSchema | 7 | Person/LifeEvent hợp lệ, thiếu giờ sinh vẫn hợp lệ, loại sự kiện sai bị từ chối, thiếu trường bị từ chối, `do_manh` và `diem_hoi_tu` ngoài khoảng bị từ chối |
| TestWeights | 4 | Chuẩn hóa tổng = 1, loại hệ thiếu dữ kiện khỏi chuẩn hóa, chuẩn hóa rỗng, tin cậy giờ sinh thấp làm giảm trọng số Tử Vi |
| TestConfluence | 6 | Ba hệ đồng thuận mức `cao`, 2-1 mức `trung_binh`, đối nghịch hoàn toàn mức `mau_thuan`, một hệ thiếu dữ kiện, tất cả thiếu dữ kiện điểm 0, tất cả trung lập mức `thap` |
| TestConflicts | 3 | Mâu thuẫn thời điểm, mâu thuẫn trong cùng hệ, phân xử khi sức tín hiệu chênh rõ |
| TestAdapters | 5 | Manh Phái xung khai khố tài lộc, Tử Vi thiếu giờ sinh, Human Design Thổ Tinh phản hồi, Human Design thiếu giờ sinh, adapter không đọc `nguon`/`ghi_chu` |
| TestRunAndCli | 4 | Tính tái lập (chạy hai lần giống hệt), sự kiện gắn người không tồn tại, CLI end-to-end trên `examples/` và kiểm lại schema từng kết quả, CLI dữ liệu sai trả mã lỗi 2 |
| TestCalibration | 2 | Hồi quy logistic đề xuất trọng số tổng = 1 và xếp đúng hệ dự báo, dữ liệu một nhãn bị từ chối |

## Ghi chú

- Dữ liệu test và demo đều tự tạo, không phải người thật.
- Test hiệu chuẩn chỉ kiểm cơ chế hồi quy trên dữ liệu tổng hợp tự tạo; không phải hiệu chuẩn thật.
- Chưa có test hiệu năng/tải; engine hiện xử lý từng sự kiện độc lập, độ phức tạp tuyến tính theo số sự kiện.
