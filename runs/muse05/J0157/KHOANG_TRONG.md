# KHOANG_TRONG — J0157 (điểm chưa chặt / chưa kiểm được)

## Lá số tham chiếu
- 7 lá số tham chiếu đều từ các trang HD công khai thương mại (live-your-humandesign.com cho 6 ca, theHumanDesignSystem.com/Jovian cho Ra). Đây là nguồn công khai hợp lệ cho unit test engine nhưng không phải nguồn học thuật độc lập; nếu một trang sửa lá số thì kỳ vọng trong test phải sửa theo kèm URL.
- Marilyn Monroe: tranh chấp PST (17:30 UTC, dùng ở đây) vs PDT (16:30 UTC). Với 16:30 UTC lá số có thể vẫn khớp các trường bề mặt — chưa kiểm ca biến thể này.
- Marie Curie: phương án giờ "ngay sau bình minh" trong ghi chép Astro-Databank chưa được tính thử; chỉ phương án trưa (AA) được dùng.
- Frida Kahlo: giờ UTC suy từ LMT (−6:36:39) tại tọa độ tham chiếu; sai số vài phút không đổi cổng/hào ở ca này nhưng chưa kiểm độ nhạy biên hào.
- Ra Uru Hu: không có giấy khai sinh công khai; giờ 00:05/00:14/00:20 đều cho cùng lá số bề mặt theo nguồn Jovian — engine dùng 00:05 UTC 05:05.

## Thiên văn
- Kinh độ dùng `FLG_SWIEPH` mặc định của pyswisseph (không đặt thư mục ephemeris ngoài, không hiệu chỉnh nutation/aberration tường minh ngoài mặc định thư viện). Sai số nghiệm Design < 1 giây cung là sai số của phép giải số so với kinh độ Mặt Trời của chính thư viện, không phải độ chính xác tuyệt đối so với thiên văn thực.
- Chưa đối chiếu kinh độ hành tinh với VSOP87/Skyfield độc lập; đối chiếu hiện tại là qua đầu ra lá số HD công bố (cổng/hào/Type...), độ phân giải tới 0,9375° (một hào) chứ không phải giây cung.
- Chưa kiểm hành vi ở biên hào cho các ca tham chiếu: nếu một thiên thể nằm sát biên hào, sai lệch nhỏ về giờ sinh có thể đổi hào/Profile. Các ca hiện tại đều khớp nhưng độ nhạy biên chưa đo.

## Quy tắc HD
- Tên Incarnation Cross (ví dụ "Right Angle Cross of...") chưa tra bảng tên theo 4 cổng — engine chỉ trả 4 cổng + góc như đề cho phép khi không có bảng.
- Authority "Ego (Manifested/Projected)" và "đường nối motor→Throat" được hiểu theo thành phần liên thông (đã kiểm chứng trên Curie/Ra); các ca Ego authority chưa có trong tập tham chiếu nên nhánh này chưa có đối chiếu trực tiếp.
- Chưa có ca tham chiếu cho Authority Sacral, Self-Projected, Mental/Environmental trong 7 ca (chỉ Emotional, Splenic và Lunar qua ca Reflector tổng hợp). Các nhánh đó có test quy tắc gián tiếp (Reflector) nhưng chưa đối chiếu lá số công bố.
- Definition Triple Split xuất hiện ở Dalí (khớp Type/Projector công bố) nhưng Definition của các lá số tham chiếu không được các trang công bố nêu trực tiếp nên chưa đối chiếu trường này.

## Phạm vi job
- Job chỉ xây engine + unit test; chưa kiểm luật thống kê Human Design nào (đó là J0158). Mọi khẳng định "khớp" ở đây chỉ là khớp lá số công bố, không phải bằng chứng dự đoán.
