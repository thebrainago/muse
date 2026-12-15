# J0132 — NOTES

## Đóng băng

- Commit đăng ký (DANG_KY_TRUOC.md): 4df3713a3f8da6048114d39c26d395f3c056ee60; sha256: 93251ea010f1eff027c70e358822c9ed371ada616cd66e54a6b3001dd8466c55 — push trước khi chọn mẫu chi tiết.
- Commit nhận định (NHAN_DINH_TRUOC.csv): 9222c7626b14112d1f693700c0b18a7ed098834a; sha256: 6f38fe2d8b0dbc2674c70c1090919c4a97d9530382905cf302e93574f588d874 — push riêng trước khi mở tiểu sử; 111 dòng (30 người × U2/U1/U4 + 7 lá số biến thể × 3), không cột kết quả thật.
- Sự kiện (SU_KIEN.csv) và NHAN_VAT.csv chỉ xuất hiện ở commit cuối. Không sửa nhận định sau đối chiếu.

## Quyết định xử lý

- Danh sách B cạn: trang đăng ký "List of conductors" chuyển hướng tới "List of principal conductors by orchestra" (367 nhạc trưởng chính đương nhiệm, 364 còn sống). Chỉ 3 người đủ điều kiện (Hofbauer, Hoffman, Saglimbeni). Theo điều khoản dự phòng của đăng ký (danh sách cạn → bù từ danh sách kế tiếp A→B→C→A), bù 7 người từ danh sách C duyệt tiếp sau họ Bland, dừng ở họ Brown. Mẫu cuối: A 10, B 3, C 17.
- Duyệt mẫu: A duyệt 23 người (bỏ 13: 10 sinh trước 1850, 3 chưa mất); B duyệt toàn bộ 367 (bỏ 364 chưa mất); C trích 1012 người duy nhất, duyệt 73 + 27 (bỏ 63 + 20: chưa mất hoặc tiểu sử quá mỏng). Hạn mức phụ: nữ 17/30 ≥ 10; sinh sau 1920 14/30 ≥ 10 — đạt không cần duyệt bổ sung thêm.
- Mã NV01–NV30 xáo trộn seed 20261219. Toàn bộ 30 ca ba trụ (không giờ sinh mức (a)/(b) nào).
- Cửa sổ chính thức: trung vị tuổi đầu và tuổi cuối của ba nhóm luận; cơ chế lấy từ nhóm gần trung vị nhất; đại vận chọn là vận chứa trung điểm cửa sổ. Mọi cửa sổ kiểm tra bằng script: span ≤ 9, U2 bắt đầu trước 75.
- MAU_THUAN ngày sinh (lá số biến thể luận riêng): NV02 Adolfs 1898 đối 1897; NV06 Adler 1882 đối 1883 và 1888 (nguồn phía còn lại chỉ cho năm, giữ ngày/tháng 03/01 — ghi rõ giả định); NV12 van Alen 1883 đối 1882; NV13 Ahrens 27/07 đối 17/07/1933; NV18 Ahlschlager 19/07 đối 20/07/1887; NV20 Brand 1922 đối 1924. Biến thể trúng U2 4/7 lá số; lá số chính của 6 người này trúng 4/6.
- NV08 Bagriantseva: khâu sự kiện phát hiện tranh cãi năm sinh 1929 (mẫu) đối 1920 (Wikipedia tiếng Nga/Ý) sau khi dự đoán đã đóng băng; tuổi tính theo 1929 đăng ký. Ca không có biến cố nên U2 không đổi; U1 tham khảo của ca này chưa chắc.
- Biến cố biên giới: 20/75 biến cố gắn cờ theo ba điều kiện đăng ký (mất cha/mẹ tuổi già; bệnh/chấn thương không rõ mức nặng; buộc rời vị trí không quyết định chính thức). Bốn ca trúng U2 chỉ nhờ biên giới: NV02, NV04, NV20, NV23.
- Tử vong do bệnh nặng/tai nạn của chính người đó tính là biến cố ở tuổi mất theo đăng ký; các ca nguyên nhân mất không rõ (NV07, NV08, NV11, NV12, NV21, NV23) không tính tử vong là biến cố.
- Hoán vị: seed 20261219, 1000 lần; phân vị 95% chạy lại khớp ở mọi phân tích. Số liệu J0117 cho phân tích gộp tái lập từ file đã nộp: 9/27, nền chéo 74/702 = 10,5%, loại biên giới 7/27 (biên giới J0117: NV14 tuổi 42 và 44, NV15 tuổi 34 theo NOTES của J0117).

## Giới hạn đã ghi

- Mức mù ở mức quy trình (lá số ẩn danh, tách vai trò), không tuyệt đối; chi tiết ở TU_KIEM.md.
- Kết quả chính đạt tiêu chí nhưng độ bền thấp; chi tiết ở TY_LE.md và KHOANG_TRONG.md.
