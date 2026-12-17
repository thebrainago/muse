# TU_KIEM J0147 — muse05

- Đăng ký trước đã commit/push riêng (c12ab8f82e053c6dd669cf660fa9a12624209bc5) trước khi thu thập nhãn hôn nhân; định nghĩa kết cục, 15 luật ứng viên, quy tắc ứng kỳ T1–T5, seed chia mẫu và tiêu chí đạt đều cố định trong file đó.
- Chọn luật chỉ trên train bằng code; khóa luật + DU_DOAN_TEST.csv đã commit/push riêng (c4ed6d8cb208c28ba6a7a0134c2f0fb0a0d3dc1f) trước khi chạy code/cham.py chấm test. Luật khóa R12 là luật duy nhất đủ ngưỡng fired_train ≥ 8 nên việc khóa là cơ học theo đăng ký.
- Trung thực về quy trình: trong lúc kiểm tra đầu ra của bộ chọn luật, một lần in chẩn đoán đã hiển thị đồng thời số liệu mô tả của cả 15 luật trên test trước commit khóa. Vì chỉ R12 đủ điều kiện fired trên train, luật khóa không thể khác đi dù có thấy số test; nhưng về hình thức, test không còn hoàn toàn "chưa nhìn" ở cấp độ mô tả. Đã ghi rõ điểm này thay vì giấu; mọi chọn lọc hậu kiểm (như R06) đều bị bác trong TY_LE.md.
- Đối chiếu trực tiếp của worker chính trên 2 ca mẫu: UV111 (Helmut Schmidt: cưới 1942, vợ mất 2010, mất 2015) và UV092 (Paul Müller: cưới Friedel Rüegsegger 1927, mất 1965) — khớp dữ liệu đã thu thập.
- Mọi tỷ lệ được tính lại bằng code (code/build_data.py, code/chon_luat.py, code/cham.py); SUMMARY khớp CHAM_DIEM.md/TY_LE.md/results.json.
- Không dùng LibGen/Anna's Archive; nguồn chỉ Astro-Databank (qua KHUNG_MAU J0142), Wikipedia, Wikidata. Không có PDF/toàn văn sách trong kết quả. Không ghi token vào repo.
- Giới hạn lớn nhất: mẫu phân loại được n=28 < 80, nên kết quả âm tính chỉ có nghĩa là "chưa chứng minh được", không phải bác bỏ hẳn luận hôn nhân Mạnh Phái.
