# J0173 — Quy tắc xử lý mâu thuẫn giữa ba hệ

Nguyên tắc chung: **không ép kết luận**. Mâu thuẫn được ghi thành danh sách chi tiết trong `ConfluenceResult.mau_thuan` (loại, hệ liên quan, mô tả, đã phân xử hay chưa, quy tắc phân xử), đồng thời hạ mức đồng thuận hoặc áp phạt điểm theo công thức trong `KIEN_TRUC.md`.

## Bốn loại mâu thuẫn

| Loại (`loai`) | Điều kiện phát hiện | Xử lý |
|---|---|---|
| `huong` | Có ít nhất một hệ `ung_ho` và một hệ `phan_doi` | Áp phạt mâu thuẫn; thử phân xử theo sức tín hiệu (dưới đây); nếu chưa phân xử được và \|raw\| < 0,25 thì `muc_dong_thuan = mau_thuan` |
| `thoi_diem` | Cửa sổ thời gian của hai hệ đủ dữ kiện không giao nhau | Không ép hai tín hiệu lệch thời điểm thành một kết luận; chặn mức `cao` |
| `thieu_du_kien` | Một hệ báo `khong_du_du_kien` | Loại hệ đó khỏi chuẩn hóa trọng số; ghi rõ lý do thiếu; không suy đoán thay |
| `trong_cung_he` | Các luật trong cùng một adapter kích hoạt ngược dấu nhau (adapter ghi vào `chi_tiet.mau_thuan_noi_bo`) | Giữ tín hiệu tổng của hệ, ghi chi tiết từng luật và valence; chặn mức `cao`; cần engine đầy đủ của hệ để phân xử thật |

## Quy tắc phân xử định sẵn (theo thứ tự ưu tiên)

1. **Độ tin cậy giờ sinh** — áp trước khi chấm điểm: trọng số Tử Vi và Manh Phái bị giảm mạnh hơn Human Design khi `do_tin_cay_gio_sinh` thấp (hệ số trong `weights.json`). Đây là phân xử mềm: hệ nhạy giờ sinh tự mất tiếng nói khi giờ sinh không chắc, thay vì bị loại hẳn — trừ khi thiếu giờ sinh hoàn toàn thì Tử Vi và Human Design tự báo `khong_du_du_kien`.
2. **Độ mạnh tín hiệu có trọng số** — với mâu thuẫn hướng, so tổng `trọng số chuẩn hóa × độ mạnh` của phía ủng hộ và phía phản đối. Chênh lệch ≥ 0,35 (`nguong_phan_xu_do_manh`) thì coi như đã phân xử được theo phía mạnh hơn và ghi quy tắc vào `quy_tac_phan_xu`; điểm vẫn chịu phạt mâu thuẫn để không che giấu bất đồng.
3. **Loại sự kiện** — đã nằm trong trọng số theo loại sự kiện (ví dụ hôn nhân/ly hôn Tử Vi nặng hơn, tài lộc Manh Phái nặng hơn), nên phân xử theo loại sự kiện diễn ra qua chuẩn hóa trọng số chứ không qua luật riêng sau đó.

## Khi không phân xử được

- Gắn mâu thuẫn vào kết quả với `da_phan_xu = false` và mô tả số liệu hai phía.
- Hạ `muc_dong_thuan`: `mau_thuan` nếu hai phía gần cân bằng, tối đa `trung_binh` nếu còn đa số rõ.
- Không đổi hướng tín hiệu của bất kỳ hệ nào, không loại hệ nào ngoài hệ thiếu dữ kiện.
- Người dùng kết quả phải đọc kèm danh sách mâu thuẫn; điểm hội tụ đơn độc không đủ để kết luận.

## Ví dụ từ demo minh họa tự tạo

- Sự kiện E08 (học vấn): Manh Phái phản đối (độ mạnh 0,15), Human Design ủng hộ (0,45), Tử Vi trung lập → mâu thuẫn `huong` chưa phân xử được, mức `mau_thuan`, điểm 0,0415.
- Sự kiện E05/E07: người thiếu giờ sinh → hai mâu thuẫn `thieu_du_kien` (Tử Vi, Human Design), chỉ Manh Phái được chấm, trọng số chuẩn hóa của Manh Phái = 1,0.
- Sự kiện E06: Tử Vi có Hóa Lộc và Hóa Kỵ cùng chạm chủ đề → mâu thuẫn `trong_cung_he`, mức bị chặn ở `trung_binh` dù cả ba hệ cùng ủng hộ.
