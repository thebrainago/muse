# J0173 — Đánh giá minh họa trên dữ liệu tự tạo

Dữ liệu: 3 nhân vật và 8 sự kiện trong `examples/`, **toàn bộ tự tạo, không phải người thật**. Không có dữ liệu sự kiện thật của nhân vật công khai trong môi trường làm việc này nên không chạy thêm bộ nào khác, và không bịa dữ liệu thật. Kết quả đầy đủ ở `DEMO_KET_QUA.json`, sinh bằng:

```bash
python confluence_engine.py --persons examples/persons.json \
    --events examples/events.json --out DEMO_KET_QUA.json
```

## Kết quả (số do code tính ra)

| Sự kiện | Loại | Điểm hội tụ | Mức đồng thuận | Manh Phái | Tử Vi | Human Design | Mâu thuẫn |
|---|---|---:|---|---|---|---|---|
| E01 | su_nghiep | 0,3067 | trung_binh | ung_ho 0,30 | trung_lap 0,00 | ung_ho 0,50 | — |
| E02 | tai_loc | -0,1733 | thap | trung_lap 0,00 | phan_doi 0,50 | trung_lap 0,00 | — |
| E03 | hon_nhan | 0,0902 | thap | ung_ho 0,30 | trung_lap 0,00 | trung_lap 0,00 | — |
| E04 | chuyen_noi_o | 0,3638 | trung_binh | trung_lap 0,00 | ung_ho 0,40 | ung_ho 0,55 | — |
| E05 | suc_khoe | 0,0000 | thap | trung_lap 0,00 | khong_du_du_kien | khong_du_du_kien | thieu_du_kien ×2 |
| E06 | ly_hon | 0,5677 | trung_binh | ung_ho 0,60 | ung_ho 0,38 | ung_ho 0,45 | trong_cung_he (Tử Vi) |
| E07 | tai_loc | -0,2100 | thap | phan_doi 0,21 | khong_du_du_kien | khong_du_du_kien | thieu_du_kien ×2 |
| E08 | hoc_van | 0,0415 | mau_thuan | phan_doi 0,15 | trung_lap 0,00 | ung_ho 0,45 | huong |

Phân bố mức đồng thuận: `trung_binh` 3/8, `thap` 4/8, `mau_thuan` 1/8, `cao` 0/8. Điểm dao động từ -0,2100 đến 0,5677.

## Đọc kết quả thế nào cho đúng

- Không sự kiện nào đạt `cao`: adapter tối thiểu thường chỉ kích hoạt 1-2 luật với độ mạnh vừa, và E06 dù cả ba hệ cùng ủng hộ vẫn bị chặn ở `trung_binh` vì mâu thuẫn trong cùng hệ Tử Vi. Đây là hành vi đúng thiết kế "không ép kết luận", không phải lỗi.
- E05/E07 cho thấy đường thiếu dữ kiện: thiếu giờ sinh thì Tử Vi và Human Design rút lui, Manh Phái nhận toàn bộ trọng số chuẩn hóa (1,0) nhưng mức vẫn `thap` vì chỉ một hệ lên tiếng.
- E08 cho thấy mâu thuẫn hướng chưa phân xử được bị gắn nhãn `mau_thuan` thay vì bị trung bình hóa lặng lẽ.
- Demo này chỉ kiểm tra **đường ống phần mềm** (schema, chuẩn hóa, thưởng/phạt, mâu thuẫn, CLI). Nó không đo độ đúng của bất kỳ hệ nào và không hiệu chuẩn trọng số; muốn đánh giá thật cần tập sự kiện có nhãn, ghi nguồn từng sự kiện, và chấm mù theo giao thức riêng.
