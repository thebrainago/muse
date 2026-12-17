# J0143 — NOTES

## Đóng băng

- Commit đăng ký (DANG_KY_TRUOC.md): c13ea31833eb7ad7548bd04acb579635581ff8ca; sha256: d4e584b4763c3017dc72804642a8a30ca6419d80c583ac380b3323f4c72cbc82 — push riêng trước khi chọn mẫu chi tiết, ngày 2026-12-17. Cỡ mẫu chốt n = 120 theo đề bài J0143.
- Commit nhận định (NHAN_DINH_TRUOC.csv): 2bd6d253323d2510736b1412c34674760f3c1d08; sha256: 37edacbfbfaa0ae2de10f8a526967fc7e9fb1af57da9bd21a90957980f4c4ee7 — 411 dòng (137 lá số × U2 chính/U4 đối chứng/U2 phụ thuật toán), push riêng ngày 2026-12-17 trước khi thu sự kiện; không cột kết quả thật. Cửa sổ chính là trung vị ba nhóm luận mù; cửa sổ phụ do code/u2_algo.py đóng băng của J0140 sinh trên cùng lá số ẩn danh.
- SU_KIEN.csv và NHAN_VAT.csv chỉ xuất hiện ở commit cuối. Không sửa nhận định sau đối chiếu.

## Quyết định xử lý

- Cỡ mẫu: n = 120 theo đề bài J0143 (chủ việc chốt phương án 120 của đăng ký J0140). Ngày chụp danh sách Wikipedia: 2026-12-17; bản sửa từng trang ghi ở THONG_TIN_NGUON.md.
- Duyệt mẫu: F1 xử lý 33 dòng (chọn 30, bỏ 3 thiếu ngày sinh đầy đủ/không xác minh được); F2 xử lý 33 (chọn 30; Charles Hitchcock Adams không có bài riêng — chuyển hướng sang con trai; David Axon, Yoshiaki Banno thiếu ngày sinh đầy đủ); F3 xử lý 43 ở lượt đầu với 9 ca bỏ qua vì lỗi truy cập 429 — các ca này được xác minh lại ở lượt bổ sung (8 đạt, Dorothea Austin thiếu ngày sinh đầy đủ), duyệt lại theo thứ tự cho điểm dừng ở thu_tu 35 (Grażyna Bacewicz là người thứ 30); F4 xử lý 30 (chọn 30/30). Khung dự phòng R1/R2 không kích hoạt. Khử trùng chéo F1→F2→F3→F4 không loại ca nào (người trùng duy nhất của bể đủ điều kiện, Dorothy Geneva Styles, nằm ngoài đoạn duyệt của cả hai khung).
- Mẫu cuối: nữ 60/120 (50%); sinh 1850–1899: 44 (36,7%), 1900–1949: 66 (55,0%), 1950+: 10 (8,3%) — lệch so với kỳ vọng đăng ký (khoảng 53% nữ; 32/59/9 theo khoảng năm sinh) vì duyệt A→Z lấy đoạn đầu bảng chữ cái của mỗi khung. Toàn bộ 120 ca giờ sinh khong_ro, lá số ba trụ. Mã NV01–NV120 xáo trộn seed 20261220.
- Ngày sinh tranh cãi: 16 người, 17 lá số biến thể luận riêng (Eva Dell'Acqua hai biến thể). Hai ca phía biến thể chỉ cho năm (Maryanne Amacher 1943, Isabel Aretz 1913) giữ ngày/tháng phía chính khi lập lá số biến thể — giả định ghi rõ, cùng cách J0132 xử lý ca Adler. Efim Bogoljubow biến thể là ngày lịch cũ 1889-04-01.
- Cửa sổ chính: trung vị tuổi đầu/tuổi cuối của ba nhóm; cơ chế lấy từ nhóm gần trung vị nhất (khoảng cách |Δđầu|+|Δcuối|, hòa thì nhóm số nhỏ hơn); đại vận chính thức là vận chứa trung điểm cửa sổ. Ba nhóm trùng đại vận ở 20/120 ca. Cơ chế chính thức không ca nào là quy tắc 6 (các nhóm dùng quy tắc 6 ở 6/23/4 ca nhưng nhóm gần trung vị nhất luôn là cơ chế quy tắc 7).
- Thuật toán phụ: code/u2_algo.py giữ nguyên bản J0140; chạy lại đối chiếu J0132 tái lập 13/30 cùng vận, 7/30 trùng cửa sổ, lệch tuổi đầu trung bình 15,17 năm. Ba cửa sổ thuật toán bắt đầu ≥ 75 (NV02, NV22, NV45) do đoạn nửa sau của vận bắt đầu 70–74; giữ nguyên đầu ra đóng băng.
- Sự kiện: tám nhóm thu độc lập theo brief định nghĩa chặt; 97 biến cố chính, 201 biến cố phụ (gồm 120 tử vong của chính người đó). NV97 biến cố 1939 xếp tu_toi/chinh theo diện lưu đày cưỡng bức — phán đoán biên ghi ở KHOANG_TRONG.md. Năm mất tranh cãi: NV34 Els Aarne (1995 đối 1997, lấy 1995), NV115 Garavito Armero (1920 đối 1919, lấy 1920); tuổi tính theo phía chính, năm mất không vào tiêu chí chính (tử vong là danh mục phụ) nên tranh cãi năm mất không đổi kết quả chính.
- Hoán vị: seed 20261220, 1000 lần chính + 100000 lần kiểm chứng (p 0,5674 / 0,5739). Kết quả thuộc vùng KHÔNG ĐẠT (p ≥ 0,10); phân tích gộp ba mẫu chỉ báo cáo như phân tích phụ đã đăng ký.

## Giới hạn đã ghi

- Mức mù ở mức quy trình (lá số ẩn danh, tách vai trò), không tuyệt đối; chi tiết ở TU_KIEM.md.
