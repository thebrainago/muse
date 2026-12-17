# NOTES J0144

- Đăng ký trước: DANG_KY_TRUOC.md lấy nguyên văn bản J0142, điền mã J0144, alias muse05, ngày 2026-12-17. Commit đăng ký: `d15695b11739ec02772720238c1de20685b83286`. sha256 file: `b462e4faf05ad035ea5519805a1b32581eb5950913d3d697b1fd63814db924d5`.
- Nhận định trước: NHAN_DINH_TRUOC.csv (100 ca, dự đoán 1: 67, dự đoán 0: 33) cùng NHAN_VAT.csv và code/tho70.py commit và push riêng trước khi tra tuổi mất. Commit nhận định: `a7166cb07b7f9c8e14952c9907376e52952ebd5b` (sau rebase qua commit J0143 của muse02). sha256 NHAN_DINH_TRUOC.csv: `4aef9e6eef93320b0c93bfedc770a9858ee206a3e440b9c6fa902bfbe94e0375`. sha256 NHAN_VAT.csv: `d6a65f18f50f38b4036ff4981b24f112d94b014a916c444d1a999388f37d7815`.
- Mẫu: UV001–UV100 của khung J0142 theo thứ tự A→Z, không loại ca nào, không bổ sung ngoài khung. J0099 không có trong repo tại thời điểm chạy nên không đối chiếu thêm được.
- Bổ sung nơi sinh cho code/tho70.py: 82 nơi sinh của mẫu, tọa độ OpenStreetMap Nominatim truy cập 2026-12-17, sửa tay Asnières-sur-Seine, Sceaux (Hauts-de-Seine), Wynyard Tasmania, hai arrondissement Paris; múi giờ chuẩn và năm giờ chuẩn theo nước/bang ghi trong bảng PLACES mở rộng của code, quy ước LMT trước năm giờ chuẩn và BST cho Anh giữ nguyên đăng ký. Saint-Pierre và St.Priest (Pháp) là tên mơ hồ, giữ tọa độ Nominatim trả về và ghi ở KHOANG_TRONG.md.
- Kết cục tra sau commit nhận định: Wikidata P570 khớp năm sinh 84 ca, biến thể tên Wikidata 3 ca (C035, C036, C061), tra web từng ca 13 ca còn lại. Nguồn từng ca ở SU_KIEN.csv.
- Thống kê: code/thong_ke.py, hoán vị 10.000 lần seed 20261220 theo đăng ký.
