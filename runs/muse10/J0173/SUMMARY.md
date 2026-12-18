# J0173 — Tóm tắt

- Engine hợp nhất Manh Phái + Tử Vi + Human Design chấm điểm hội tụ [-1, 1] cho sự kiện đời người, chạy Python thuần, CLI đầy đủ.
- Schema JSON draft 2020-12 cho Person, LifeEvent, SystemSignal, ConfluenceResult; kiểm hợp lệ đầu vào/đầu ra bằng jsonschema (có bộ kiểm dự phòng tự viết).
- Trọng số theo hệ và loại sự kiện trong weights.json, chuẩn hóa trên hệ đủ dữ kiện, nhân hệ số tin cậy giờ sinh; ghi rõ là giả định thiết kế chưa hiệu chuẩn.
- Công thức: trung bình có trọng số của hướng × độ mạnh, thưởng khi ≥ 2 hệ cùng hướng, phạt khi mâu thuẫn hướng.
- Bốn loại mâu thuẫn (hướng, thời điểm, thiếu dữ kiện, trong cùng hệ) với quy tắc phân xử định sẵn; không phân xử được thì gắn nhãn và hạ mức đồng thuận, không ép kết luận.
- Ba adapter quy tắc tối thiểu tự viết, tổng 17 luật (MP01-MP07, TV01-TV05, HD01-HD05), giao diện chung signal(person, event); giới hạn ghi rõ trong từng file và KHOANG_TRONG.md.
- Cơ chế hiệu chuẩn bằng hồi quy logistic L2 tự viết đã cài và có test, nhưng chưa chạy trên dữ liệu thật và không tự nhận đã hiệu chuẩn.
- Unit test: 31/31 đạt, phủ schema, chuẩn hóa, các kịch bản đồng thuận/mâu thuẫn/thiếu dữ kiện, từng loại mâu thuẫn, tái lập, CLI end-to-end.
- Demo trên 3 nhân vật và 8 sự kiện tự tạo: trung_binh 3, thap 4, mau_thuan 1, cao 0; điểm từ -0,2100 đến 0,5677.
- Không trích cổ thư, không dùng tài liệu thương mại; nguồn và ranh giới suy diễn ghi trong NGUON.md.
- Khoảng trống chính: chưa có engine lá số thật cho từng hệ, chưa có dữ liệu có nhãn để hiệu chuẩn, chưa đối chiếu bản văn cổ.
