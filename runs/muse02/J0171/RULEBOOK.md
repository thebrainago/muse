# RULEBOOK — Hệ thống quy tắc Tử Vi Đẩu Số từ cổ thư công cộng (J0171)

Bộ quy tắc này hệ thống hóa giáo lý Tử Vi Đẩu Số cổ điển từ 《紫微斗數全書》 (Tử Vi Đẩu Số Toàn Thư), 《太微賦》 (Thái Vi Phú), 《骨髓賦》 (Cốt Tủy Phú) và các thiên đi kèm Toàn Thư, thành luật đọc được bằng máy trong `rules.json` (98 luật, 90 luật kiểm định được bằng code). Mọi trích dẫn nguyên văn đều ngắn (≤ 100 chữ) và đã đối chiếu bản văn; phần còn lại là diễn giải tiếng Việt tự viết. Nguồn và mức đối chiếu ghi ở `NGUON.md`; khoảng trống ghi ở `KHOANG_TRONG.md`.

## Cách đọc bộ quy tắc

1. Lập lá số bằng `code/tuvi_core.py` (an Mệnh/Thân, định cục, an Tử Vi, vòng 14 chính tinh, phụ tinh, Tứ Hóa, tam phương tứ chính, đại hạn/tiểu hạn/lưu niên).
2. Luận theo thứ tự: chính tinh thủ Mệnh và miếu hãm → tam phương tứ chính hội chiếu → phụ tinh cát sát → Tứ Hóa → cách cục (kiểm điều kiện phá cách) → từng cung chức năng → hạn.
3. Mỗi luật trong `rules.json` có `dieu_kien` (logic trên lá số), `ket_luan`, `dieu_kien_pha` (điều kiện làm giảm/phá kết luận) và `ma_gia_code` (mã giả). Luật trúng điều kiện nhưng trúng cả điều kiện phá thì phải giảm mức kết luận, không kết luận tuyệt đối.
4. Hạn luận theo ba lớp đại hạn – tiểu hạn – lưu niên hợp lại, không luận một lớp riêng lẻ.

## 1. Mười bốn chính tinh (十四主星)

| Sao | Hán | Ngũ hành | Âm dương | Hệ | Tính chất | Ý nghĩa khi thủ Mệnh |
|---|---|---|---|---|---|---|
| Tử Vi | 紫微 | Thổ | Dương | Bắc Đẩu | Đế tinh, chủ tôn quý, lãnh đạo, bao dung; cần phụ tá (Tả Hữu, Xương Khúc, Khôi Việt) mới phát huy. | Thủ Mệnh: khí chất lãnh đạo, trọng danh dự, thích làm chủ; cô độc nếu thiếu cát tinh hội chiếu. |
| Thiên Cơ | 天機 | Mộc | Âm | Nam Đẩu | Mưu trí, biến động, cơ mưu; chủ trí tuệ, kế hoạch, dịch chuyển. | Thủ Mệnh: thông minh, linh hoạt, hay thay đổi, giỏi tính toán; dễ bất an, lo xa. |
| Thái Dương | 太陽 | Hỏa | Dương | Trung Thiên | Quang minh, bác ái, chủ quý (danh vị), cha, chồng; sáng ở ban ngày (Dần–Ngọ), tối ở ban đêm. | Thủ Mệnh: nhiệt tình, thẳng thắn, trọng danh; đắc địa thì quý hiển, hãm địa thì lao tâm, hao sức vì người. |
| Vũ Khúc | 武曲 | Kim | Âm | Bắc Đẩu | Tài tinh, chủ tiền tài, quyết đoán, cương nghị; hành động thực tế. | Thủ Mệnh: cương quyết, giỏi quản lý tài chính, trọng thực tế; cô khắc trong tình cảm nếu gặp sát tinh. |
| Thiên Đồng | 天同 | Thủy | Dương | Nam Đẩu | Phúc tinh, chủ hưởng thụ, hòa nhã, lười tranh đấu; phúc hậu, ôn hòa. | Thủ Mệnh: hiền hòa, dễ thỏa mãn, trọng hưởng thụ; thiếu chí tiến thủ nếu không có cát hóa kích phát. |
| Liêm Trinh | 廉貞 | Hỏa | Âm | Bắc Đẩu | Đào hoa kiêm quan lộc, chủ tình cảm, quy tắc, tù ngục (hình pháp); đa diện: thanh liêm hoặc phóng túng tùy hội chiếu. | Thủ Mệnh: đa tình, trọng nguyên tắc, có sức hút; đắc địa thì thanh quý, hãm địa gặp sát thì thị phi, quan tụng. |
| Thiên Phủ | 天府 | Thổ | Dương | Nam Đẩu | Kho tàng, chủ tài khố, ổn định, bao dung; quản lý, tích lũy. | Thủ Mệnh: ổn trọng, giỏi quản lý, có tài tích lũy, đời sống sung túc; hơi bảo thủ. |
| Thái Âm | 太陰 | Thủy | Âm | Trung Thiên | Chủ phú (tài sản), mẹ, vợ; dịu dàng, tinh tế; sáng ban đêm (Dậu–Sửu), tối ban ngày. | Thủ Mệnh: ôn nhu, tinh tế, giỏi tích lũy tài sản; đắc địa thì phú quý, hãm địa thì đa sầu, bất an. |
| Tham Lang | 貪狼 | Thủy (đới Mộc) | Dương | Bắc Đẩu | Đào hoa, dục vọng, đa tài đa nghệ; chủ giao tế, hưởng lạc, học thuật đa dạng; gặp Hỏa/Linh thì phát bạo. | Thủ Mệnh: đa tài, khéo giao tế, ham học hỏi lẫn hưởng thụ; dễ sa đà nếu hãm địa gặp sát. |
| Cự Môn | 巨門 | Thủy | Âm | Bắc Đẩu | Ám tinh, chủ khẩu thiệt, thị phi; cũng chủ tài ăn nói, nghiên cứu, giảng dạy khi đắc địa hóa cát. | Thủ Mệnh: giỏi ăn nói, hay nghi ngờ, dễ thị phi; đắc địa hóa Lộc/Khoa thì thành tài biện luận, giáo dục. |
| Thiên Tướng | 天相 | Thủy | Dương | Nam Đẩu | Ấn tinh, chủ phụ tá, trung thành, trọng tín nghĩa, ngoại hình đoan chính. | Thủ Mệnh: trung hậu, trọng nghĩa khí, giỏi phò tá; cần sao mạnh hội chiếu mới tự lập lớn. |
| Thiên Lương | 天梁 | Thổ (đới Mộc) | Dương | Nam Đẩu | Ấm tinh, chủ che chở, giải nạn, thọ; thanh cao, thích giúp người, hợp nghề y, giáo dục, giám sát. | Thủ Mệnh: nhân hậu, thanh cao, gặp nạn có người cứu; đôi khi cô cao, khó gần. |
| Thất Sát | 七殺 | Kim (đới Hỏa) | Dương | Nam Đẩu | Tướng tinh, chủ uy quyền, quyết liệt, khai sáng; thành bại nhanh, hợp quân sự, quản trị, cạnh tranh. | Thủ Mệnh: quyết đoán, dám làm, uy nghiêm; đắc địa hội cát thì quyền quý, hãm địa gặp sát thì hình thương, cô độc. |
| Phá Quân | 破軍 | Thủy | Âm | Bắc Đẩu | Hao tinh, chủ phá cũ lập mới, biến động lớn; tiên phong, không an phận. | Thủ Mệnh: mạnh mẽ, thích đổi mới, đời nhiều biến động; đắc địa hóa Quyền/Lộc thì khai sáng thành công, hãm địa thì hao tán. |

### Miếu / vượng / hãm địa theo cung (bản rút gọn dùng cho code)

Bảng dưới rút gọn từ truyền thống 《十二宮廟旺落陷圖》 của Toàn Thư thành ba mức miếu – vượng – hãm; cung không liệt kê là bình hòa/đắc địa nhẹ. Bản đầy đủ năm mức (miếu, vượng, đắc địa, bình hòa, hãm) theo từng cung là khoảng trống ghi ở `KHOANG_TRONG.md`. Nguyên tắc cổ thư: 'Nhập miếu vi kỳ, thất độ vi hư' — sao nhập miếu thì kỳ diệu, mất độ thì hư (Thái Vi Phú).

| Sao | Miếu địa | Vượng địa | Hãm địa |
|---|---|---|---|
| Tử Vi | Ngọ | Dần, Thân | Mão, Dậu, Tý, Hợi, Sửu, Mùi, Thìn, Tuất, Tỵ |
| Thiên Cơ | Mão, Thìn, Ngọ, Thân | Tý, Dần, Tuất | Sửu, Mùi, Hợi, Dậu, Tỵ |
| Thái Dương | Ngọ | Dần, Mão, Thìn, Tỵ | Tuất, Hợi, Tý, Sửu, Mùi, Thân, Dậu |
| Vũ Khúc | Thìn, Tuất, Sửu, Mùi | Tý, Ngọ, Dần, Thân | Mão, Dậu, Tỵ, Hợi |
| Thiên Đồng | Tý, Dần, Mão, Thân | Ngọ, Hợi, Sửu | Thìn, Tuất, Mùi, Dậu, Tỵ |
| Liêm Trinh | Dần, Ngọ, Thân | Tý, Thìn, Tuất | Tỵ, Hợi, Sửu, Mùi, Mão, Dậu |
| Thiên Phủ | Tý, Ngọ, Dần, Thân | Thìn, Tuất, Sửu, Mùi, Tỵ, Hợi | Mão, Dậu |
| Thái Âm | Tý, Hợi | Tuất, Dậu, Thân, Sửu | Dần, Mão, Thìn, Tỵ, Ngọ, Mùi |
| Tham Lang | Thìn, Tuất, Sửu, Mùi | Tý, Ngọ, Dần, Thân | Mão, Dậu, Tỵ, Hợi |
| Cự Môn | Dần, Thân, Tý, Ngọ | Mão, Dậu, Hợi | Thìn, Tuất, Sửu, Mùi, Tỵ |
| Thiên Tướng | Dần, Ngọ, Thân | Tý, Thìn, Tuất, Mão, Dậu, Tỵ | Sửu, Mùi, Hợi |
| Thiên Lương | Ngọ, Thìn, Tuất, Sửu, Mùi | Dần, Thân, Tý | Mão, Dậu, Tỵ, Hợi |
| Thất Sát | Dần, Thân, Ngọ, Tý | Thìn, Tuất | Mão, Dậu, Sửu, Mùi, Tỵ, Hợi |
| Phá Quân | Tý, Ngọ | Thìn, Tuất, Sửu, Mùi, Dần, Thân | Mão, Dậu, Tỵ, Hợi |

### Tổ hợp chính tinh thường gặp

- **Tử Phủ đồng cung** (TV015): Tử Vi và Thiên Phủ đồng cung (chỉ tại Dần hoặc Thân theo vòng sao): đế tinh gặp kho tàng, cổ thư gọi 'Tử Phủ đồng cung, chung thân phúc hậu' — vừa quý vừa phú, nền tảng vững. Kết luận: Quý phú song toàn, nền tảng sự nghiệp và tài sản vững; phát huy mạnh nhất khi có Tả Hữu, Xương Khúc hội chiếu. Phá cách: Đồng cung tại Dần/Thân nhưng gặp Không Kiếp, sát tinh xung phá: kho trống, quý mà không phú; thiếu cát tinh phò tá thì giảm cách.
- **Tử Tướng đồng cung/đối chiếu** (TV016): Tử Vi gặp Thiên Tướng (đồng cung tại Thìn Tuất, hoặc hội chiếu): đế tinh có ấn tinh phò tá, chủ quý hiển, có địa vị quản lý; Tử Vi cư Thìn Tuất gặp Phá Quân đối chiếu thì 'phú nhi bất quý, hữu hư danh' theo Cốt Tủy Phú nếu thiếu cát tinh. Kết luận: Có địa vị và khả năng quản lý; quý hiển khi hội thêm cát tinh, Hóa Quyền/Khoa. Phá cách: Tử Vi Thìn Tuất gặp Phá Quân xung chiếu mà không có cát tinh cứu: phú mà hư danh; Thiên Tướng bị giáp Kình Đà/Liêm Trinh thì phá cách.
- **Cơ Nguyệt Đồng Lương hội chiếu** (TV017): Thiên Cơ, Thái Âm, Thiên Đồng, Thiên Lương hội chiếu tam phương tứ chính của Mệnh (Cơ Nguyệt Đồng Lương): tổ hợp văn nhã, phúc hậu, hợp công chức, giáo dục, hành chính; cổ thư: 'Cơ Nguyệt Đồng Lương tác lại nhân' — làm quan lại, công chức ổn định. Kết luận: Hợp nghề công chức, giáo dục, hành chính; đời ổn định, phúc hậu; phát đạt hơn khi có Hóa Lộc/Khoa, Xương Khúc hội chiếu. Phá cách: Bốn sao đều hãm địa hoặc gặp sát tinh, Hóa Kỵ xung phá: phúc giảm, dễ an phận, trì trệ; Thái Âm hãm địa thì tài phúc giảm.
- **Sát Phá Tham hội chiếu** (TV018): Thất Sát, Phá Quân, Tham Lang hội chiếu tam phương tứ chính của Mệnh (Sát Phá Tham): tổ hợp khai sáng, biến động, hợp cạnh tranh, kinh doanh, quân sự; cổ thư: 'Thất Sát Phá Quân nghi xuất ngoại' — hợp lập nghiệp xa nhà, tiên phá hậu thành. Kết luận: Khả năng khai sáng và cạnh tranh mạnh; thành tựu lớn khi đắc địa, có Hóa Quyền/Lộc; đời nhiều biến động, hợp xuất ngoại lập nghiệp. Phá cách: Ba sao hãm địa gặp thêm Kình Đà Hỏa Linh, Không Kiếp: biến động thành phá tán, hình thương; thiếu Hóa Quyền/Lộc thì khó tụ tài.
- **Cự Nhật đồng cung/đối chiếu** (TV019): Cự Môn gặp Thái Dương (đồng cung tại Dần Thân, hoặc đối chiếu): Thái Dương hóa giải ám tính của Cự Môn, chủ quý hiển, danh tiếng nhờ ngôn ngữ, ngoại giao; cổ thư: 'Cự Nhật đồng cung, quan phong tam đại'. Kết luận: Quý hiển, tài ăn nói và danh tiếng tốt; hợp ngoại giao, truyền thông, giáo dục; mạnh nhất khi Thái Dương đắc địa, có Hóa Lộc/Khoa. Phá cách: Thái Dương hãm địa hoặc Hóa Kỵ: Cự Môn ám tính không được giải, thị phi; Cự Môn hãm địa gặp sát tinh thì phá cách.
- **Nhật Nguyệt đồng cung** (TV020): Thái Dương và Thái Âm đồng cung (Sửu Mùi): Nhật Nguyệt cùng sáng, chủ quý phú song toàn khi đắc địa hội cát; tại Sửu là cách 'Nhật Nguyệt đồng lâm' cổ thư khen; cần xem sinh ban ngày hay ban đêm để định sao nào mạnh hơn. Kết luận: Quý phú song toàn, danh tiếng và tài sản đều có; phát huy khi có Hóa Khoa/Lộc, Xương Khúc hội chiếu. Phá cách: Nhật Nguyệt đồng cung mà gặp sát tinh, Hóa Kỵ xung phá: danh tài đều tổn; sinh giờ không hợp (Dương hãm ban đêm, Âm hãm ban ngày) thì giảm sáng.
- **Nhật Nguyệt phản bối** (TV021): Thái Dương hãm địa (Tuất đến Sửu) và Thái Âm hãm địa (Dần đến Mùi) cùng lúc, tức Nhật Nguyệt đều mất sáng: cổ thư kiêng nhất 'Nhật Nguyệt tối hiềm phản bối' — chủ danh tài đều khó, lao tâm, cần cát tinh và Hóa Khoa/Lộc cứu giải mới giảm hung. Kết luận: Danh vị và tài lộc đều trắc trở, dễ lao tâm; cần Hóa Khoa, Hóa Lộc, cát tinh hội chiếu để cứu giải, hợp nghề kỹ thuật, nghiên cứu kín đáo hơn là công chúng. Phá cách: Một trong hai sao đắc địa hoặc được Hóa Lộc/Khoa, cát tinh hội chiếu mạnh: phản bối được giải một phần; mệnh có chính tinh mạnh khác (Tử Phủ) hội chiếu thì giảm hung rõ.
- **Vũ Tham đồng cung** (TV022): Vũ Khúc và Tham Lang đồng cung (Sửu Mùi, hoặc đối chiếu Thìn Tuất): tài tinh gặp đào hoa đa tài, chủ phát tài nhờ giao tế, kinh doanh; cổ thư: 'Tham Vũ đồng hành, uy trấn biên di' khi đắc địa hội cát; tại Sửu Mùi là 'Tham Vũ mộ trung cư, tam thập tài phát phúc' — phát muộn sau 30. Kết luận: Khả năng phát tài nhờ kinh doanh, giao tế; phát đạt muộn mà bền khi tại mộ địa (Sửu Mùi Thìn Tuất) hội cát. Phá cách: Vũ Tham hãm địa gặp sát tinh, Hóa Kỵ: tài tụ tán, đào hoa thị phi; thiếu Hóa Lộc/Quyền thì khó phát lớn.

## 2. Phụ tinh quan trọng

| Sao | Hán | Ngũ hành | Cát/hung | Ý nghĩa và tổ hợp |
|---|---|---|---|---|
| Tả Phù | 左輔 | Thổ | cát | Trợ lực, quý nhân, phò tá; tăng sức cho chính tinh đi cùng, nhất là Tử Vi, Thiên Phủ. |
| Hữu Bật | 右弼 | Thủy | cát | Trợ lực mềm, nhân duyên, phò tá; cùng Tả Phù tạo thế 'phụ bật giáp/拱'. |
| Văn Xương | 文昌 | Kim | cát | Văn học, khoa cử, văn thư, danh tiếng học thuật; hóa Kỵ thì trắc trở giấy tờ, thi cử. |
| Văn Khúc | 文曲 | Thủy | cát | Tài nghệ, nghệ thuật, khẩu tài, đào hoa văn nhã; hóa Kỵ thì thị phi văn thư. |
| Thiên Khôi | 天魁 | Hỏa | cát | Quý nhân dương, cơ hội, đề bạt; 'khôi việt giáp mệnh' chủ quý hiển. |
| Thiên Việt | 天鉞 | Hỏa | cát | Quý nhân âm, trợ giúp kín đáo; cùng Thiên Khôi tạo thế 'tọa quý hướng quý'. |
| Lộc Tồn | 祿存 | Thổ | cát | Tài lộc bền, tích lũy, phúc thọ; bị Kình Đà giáp hai bên nên 'lộc tồn giáp kình đà' vừa có lộc vừa có áp lực. |
| Thiên Mã | 天馬 | Hỏa | trung tính thiên cát | Dịch chuyển, đi xa, biến động; gặp Lộc (Lộc Tồn/Hóa Lộc) thành 'Lộc Mã giao trì' chủ phát tài nhờ di chuyển. |
| Kình Dương | 擎羊 | Kim | hung (sát) | Hình thương, cạnh tranh, quyết liệt; đắc địa (Thìn Tuất Sửu Mùi) gặp cát tinh thì thành uy quyền ('mã đầu đới kiếm'). |
| Đà La | 陀羅 | Kim | hung (sát) | Trì trệ, dây dưa, ám tật, thị phi kéo dài; đắc địa thì giảm hung, hóa thành bền bỉ. |
| Hỏa Tinh | 火星 | Hỏa | hung (sát) | Bộc phát, nóng nảy, hỏa tai, đột biến; gặp Tham Lang đắc địa thành cách Hỏa Tham phát bạo. |
| Linh Tinh | 鈴星 | Hỏa | hung (sát) | Âm ỉ, đột ngột, tai họa bất ngờ; gặp Tham Lang đắc địa thành cách Linh Tham. |
| Địa Không | 地空 | Hỏa | hung (hao) | Hư hao, trống rỗng, phá tài, tư tưởng siêu thoát; gặp cát tinh thì giảm, hợp tu hành, nghiên cứu huyền học. |
| Địa Kiếp | 地劫 | Hỏa | hung (hao) | Kiếp đoạt, hao tán, trắc trở bất ngờ; 'không kiếp giáp mệnh' chủ nghèo khó nếu không có cát tinh chế hóa. |

Quy tắc an phụ tinh cài trong `tuvi_core.an_phu_tinh`: Tả Phù Thìn khởi tháng 1 đếm thuận, Hữu Bật Tuất khởi tháng 1 đếm nghịch; Văn Xương Tuất khởi giờ Tý đếm nghịch, Văn Khúc Thìn khởi giờ Tý đếm thuận; Thiên Khôi/Việt và Lộc Tồn theo can năm (Kình Dương = Lộc Tồn + 1, Đà La = Lộc Tồn − 1); Thiên Mã theo tam hợp chi năm; Địa Không Hợi khởi giờ Tý đếm nghịch, Địa Kiếp Hợi khởi giờ Tý đếm thuận; Hỏa Tinh khởi theo tam hợp chi năm đếm thuận tới giờ sinh, Linh Tinh khởi theo tam hợp chi năm đếm nghịch tới giờ sinh (trường phái khác đếm thuận cho Linh, xem `KHOANG_TRONG.md`).

- **Tả Phù Hữu Bật hội chiếu Mệnh** (TV023): Có quý nhân và trợ lực, chính tinh Mệnh phát huy tối đa; hợp làm việc nhóm, được đề bạt. Phá cách: Chỉ một trong hai sao hội chiếu mà sao còn lại gặp sát tinh: trợ lực yếu; Tả Hữu gặp Không Kiếp thì trợ lực hư hao.
- **Tả Hữu giáp Mệnh** (TV024): Quý nhân phò tá sát sao, địa vị vững; với Tử Vi thủ Mệnh là cách 'phụ bật giáp đế' thượng phẩm. Phá cách: Hai cung kề đồng thời có sát tinh (Kình Đà Hỏa Linh) giáp: trợ lực bị sát khí lấn, giảm cát; Mệnh vô chính diệu mà chỉ có Tả Hữu giáp thì vẫn cần đối cung có sao mạnh.
- **Văn Xương Văn Khúc hội chiếu Mệnh** (TV025): Học vấn và tài nghệ tốt, danh tiếng văn học; hợp giáo dục, văn chương, nghệ thuật, thi cử. Phá cách: Xương Khúc hóa Kỵ (can Tân Xương Kỵ, can Kỷ Khúc Kỵ): trắc trở văn thư, thi cử, thị phi giấy tờ; gặp sát tinh thì văn tài bị phá.
- **Thiên Khôi Thiên Việt hội chiếu Mệnh** (TV026): Quý nhân trợ giúp, cơ hội thăng tiến, danh vị tốt; hợp vị trí cần đề bạt, thi cử. Phá cách: Khôi Việt gặp Không Kiếp, sát tinh: quý nhân hư, cơ hội đến rồi mất; chỉ một sao hội chiếu thì lực yếu hơn.
- **Lộc Tồn thủ Mệnh/Tài Bạch** (TV027): Tài lộc bền vững, khả năng tích lũy tốt, phúc thọ; hợp tích sản, bất động sản. Phá cách: Lộc Tồn gặp Địa Không Địa Kiếp đồng cung/xung chiếu: 'Lộc phùng xung phá, cát xứ tàng hung' — lộc bị phá, hao tán; gặp Hóa Kỵ xung chiếu cũng giảm lộc.
- **Thiên Mã hội Lộc (Lộc Mã giao trì)** (TV028): Tài lộc đến từ di chuyển, xuất ngoại, kinh doanh xa; càng động càng phát. Phá cách: Thiên Mã gặp Địa Không Địa Kiếp: 'Mã ngộ không vong, chung thân bôn tẩu' — chạy ngược xuôi mà không tụ tài; Mã gặp Hóa Kỵ xung chiếu cũng giảm phát.
- **Kình Dương đắc địa** (TV029): Uy quyền, quyết đoán, hợp quân sự, pháp luật, cạnh tranh; sát khí được chế hóa thành sức mạnh. Phá cách: Kình Dương hãm địa (Tý Ngọ Mão Dậu) gặp thêm sát tinh: hình thương, tai nạn, thị phi pháp lý; tại Mệnh/Thân càng nặng.
- **Kình Dương hãm địa thủ Mệnh** (TV030): Cần thận trọng về tai nạn, pháp lý; hợp nghề dùng sát khí có kiểm soát (quân sự, y khoa phẫu thuật) để hóa giải. Phá cách: Kình Dương được cát tinh hội chiếu, chính tinh Mệnh đắc địa hóa Quyền: sát khí được chế, giảm hung, có thể thành uy quyền.
- **Đà La thủ Mệnh/Tật Ách** (TV031): Sự việc hay dây dưa, chậm trễ; sức khỏe cần chú ý bệnh mãn tính; đắc địa thì bền bỉ thành công muộn. Phá cách: Đà La đắc địa hội cát tinh, Hóa Khoa: trì trệ giảm, thành kiên nhẫn; gặp thêm Hóa Kỵ, sát tinh thì hung tăng.
- **Hỏa Tinh Linh Tinh hội chiếu Mệnh** (TV032): Tính cách nóng vội, đời nhiều đột biến; phát bạo nếu gặp Tham Lang đắc địa, tai họa nếu gặp sao hãm địa. Phá cách: Hỏa Linh gặp cát tinh, chính tinh đắc địa hóa cát: đột biến hóa thành cơ hội; Hỏa Linh tại cung hãm địa của chính tinh đi cùng thì hung tăng.
- **Địa Không Địa Kiếp giáp Mệnh** (TV033): Tài lộc khó tụ, đời nhiều trắc trở hư hao; hợp nghề sáng tạo, huyền học, tu hành nếu có cát tinh chế hóa. Phá cách: Mệnh có chính tinh đắc địa hóa Lộc/Quyền, cát tinh hội chiếu mạnh: Không Kiếp bị chế, giảm hao; Không Kiếp tại Mão Dậu (tứ chính) cổ thư còn gọi 'Mão Dậu nhị không' có thể phát về tư tưởng.
- **Địa Không Địa Kiếp thủ Tài Bạch** (TV034): Tài lộc tụ tán thất thường, cần quản lý rủi ro; hợp nghề sáng tạo, tư vấn, lưu động. Phá cách: Tài Bạch có Vũ Khúc, Thiên Phủ đắc địa hóa Lộc hội chiếu: hao giảm, vẫn tích lũy được; gặp Hóa Lộc tại Tài Bạch thì cứu giải một phần.
- **Xương Khúc hóa Kỵ** (TV035): Cần cẩn thận giấy tờ, thi cử, hợp đồng; danh tiếng học thuật dễ bị thị phi. Phá cách: Xương Khúc hóa Kỵ mà đắc địa, có Hóa Khoa hội chiếu: trắc trở giảm, thành cẩn trọng văn thư; gặp cát tinh thì cứu giải.
- **Lộc Tồn bị Kình Đà giáp** (TV036): Có tài lộc nhưng kèm áp lực; vị trí Lộc Tồn đắc địa (Mệnh, Tài, Điền) và không bị xung phá thì lộc bền. Phá cách: Lộc Tồn gặp Không Kiếp, Hóa Kỵ xung chiếu: lộc bị phá, 'cát xứ tàng hung'; Lộc Tồn tại cung yếu (Nô Bộc) thì lộc khó hưởng trọn.
- **Thiên Mã thủ Mệnh/Thiên Di** (TV037): Hợp nghề di chuyển, xuất ngoại, kinh doanh xa; càng động càng có cơ hội khi Mã hội Lộc. Phá cách: Mã gặp Không Kiếp: bôn ba không tụ tài; Mã gặp sát tinh tại Thiên Di: tai nạn di chuyển, cần thận trọng.
- **Sát tinh đắc địa chế hóa** (TV038): Sát tinh được chế hóa thì thành sức mạnh cạnh tranh, uy quyền; không được chế thì thành hình thương, tai họa. Phá cách: Sát tinh hãm địa, hội thêm Hóa Kỵ, Không Kiếp: không chế hóa được, hung tăng; chính tinh đi cùng hãm địa thì sát khí lấn át.

## 3. Tứ Hóa (四化)

Bảng Tứ Hóa theo Toàn Thư quyển hai 〈安祿權科忌四星變化訣〉, khẩu quyết: 甲廉破武陽，乙機梁紫陰，丙同機昌廉，丁陰同機巨，戊貪陰弼機，己武貪梁曲，庚陽武陰同，辛巨陽曲昌，壬梁紫府武，癸破巨陰貪. Thứ tự mỗi câu: Hóa Lộc, Hóa Quyền, Hóa Khoa, Hóa Kỵ. Bảng máy đọc ở `BANG_TU_HOA.csv`.

| Can năm | Hóa Lộc | Hóa Quyền | Hóa Khoa | Hóa Kỵ |
|---|---|---|---|---|
| Giáp (甲) | Liêm Trinh | Phá Quân | Vũ Khúc | Thái Dương |
| Ất (乙) | Thiên Cơ | Thiên Lương | Tử Vi | Thái Âm |
| Bính (丙) | Thiên Đồng | Thiên Cơ | Văn Xương | Liêm Trinh |
| Đinh (丁) | Thái Âm | Thiên Đồng | Thiên Cơ | Cự Môn |
| Mậu (戊) | Tham Lang | Thái Âm | Hữu Bật | Thiên Cơ |
| Kỷ (己) | Vũ Khúc | Tham Lang | Thiên Lương | Văn Khúc |
| Canh (庚) | Thái Dương | Vũ Khúc | Thái Âm | Thiên Đồng |
| Tân (辛) | Cự Môn | Thái Dương | Văn Khúc | Văn Xương |
| Nhâm (壬) | Thiên Lương | Tử Vi | Thiên Phủ | Vũ Khúc |
| Quý (癸) | Phá Quân | Cự Môn | Thái Âm | Tham Lang |

Khác biệt trường phái (không dùng làm mặc định, chỉ ghi chú):
- Can Mậu, Hóa Khoa: Toàn Thư dùng Hữu Bật. Một số phái dùng Thái Dương hóa Khoa cho can Mậu. Khẩu quyết Toàn Thư: 戊貪陰弼機 — 'bật' là Hữu Bật (右弼).
- Can Canh, Hóa Khoa/Hóa Kỵ: Toàn Thư dùng Thái Âm Khoa, Thiên Đồng Kỵ. Phái khác: Thiên Đồng Khoa, Thái Âm Kỵ; hoặc Thiên Phủ Khoa. Khẩu quyết Toàn Thư: 庚陽武陰同 — Âm Khoa, Đồng Kỵ. Đây là can tranh cãi nhiều nhất.
- Can Nhâm, Hóa Khoa: Toàn Thư dùng Thiên Phủ. Một số phái dùng Tả Phù hóa Khoa cho can Nhâm. Khẩu quyết Toàn Thư: 壬梁紫府武 — 'phủ' là Thiên Phủ (天府).

Ý nghĩa: Hóa Lộc chủ phúc tài và duyên phận; Hóa Quyền chủ quyền lực và chủ động; Hóa Khoa chủ danh tiếng, học vấn, văn thư và giải nạn nhẹ; Hóa Kỵ chủ chấp trước, trắc trở, thị phi ở cung sao hóa Kỵ tọa thủ, và xung chiếu cung đối diện. Sao hóa Kỵ đắc địa (miếu vượng) thì giảm hung, nhất là Nhật Nguyệt hóa Kỵ đắc địa. Chi tiết từng luật ở nhóm `tu_hoa` trong `rules.json`:

- **Hóa Lộc chủ phúc tài** (TV039): Cung có Hóa Lộc được tăng tài phúc, thuận lợi, nhân duyên; sao hóa Lộc phát huy mặt cát của sao đó. Phá cách: Hóa Lộc gặp Địa Không Địa Kiếp đồng cung/xung chiếu, hoặc sao hóa Lộc hãm địa: lộc hư hao, 'cát xứ tàng hung'.
- **Hóa Quyền chủ quyền lực** (TV040): Tăng quyền chủ động và địa vị ở cung có Hóa Quyền; hợp vị trí lãnh đạo, quản lý. Phá cách: Hóa Quyền gặp sát tinh, Hóa Kỵ xung chiếu: tranh quyền, áp lực, dễ xung đột; sao hóa Quyền hãm địa thì quyền hư.
- **Hóa Khoa chủ danh tiếng** (TV041): Danh tiếng, học vấn, văn thư thuận lợi ở cung có Hóa Khoa; có tác dụng giảm nhẹ hung của sát tinh đi cùng. Phá cách: Hóa Khoa gặp sát tinh nặng, sao hóa Khoa hãm địa: danh tiếng trắc trở, 'Khoa tinh cư ư hãm địa, đăng hỏa tân cần' — học hành vất vả.
- **Hóa Kỵ chủ chấp trước trắc trở** (TV042): Cung có Hóa Kỵ là trọng điểm trắc trở và chấp trước; cần xem sao hóa Kỵ miếu hãm và cát tinh cứu giải. Phá cách: Sao hóa Kỵ đắc địa (miếu vượng) và có Hóa Khoa/Lộc hội chiếu: Kỵ giảm hung, thành chuyên tâm, bền bỉ; Nhật Nguyệt hóa Kỵ đắc địa cổ thư còn luận là cát theo điều kiện riêng.
- **Hóa Lộc nhập Mệnh/Tài/Quan** (TV043): Tài phúc, sự nghiệp thuận lợi, dễ phát đạt; song Lộc hội chiếu là cách phú quý. Phá cách: Hóa Lộc tại tam phương tài quan nhưng gặp Không Kiếp xung phá, Hóa Kỵ xung chiếu: lộc bị phá, phát rồi hao.
- **Hóa Quyền nhập Mệnh/Quan Lộc** (TV044): Địa vị và quyền chủ động trong sự nghiệp mạnh; hợp vị trí quản lý, lãnh đạo. Phá cách: Hóa Quyền gặp sát tinh, Hóa Kỵ xung chiếu: tranh quyền, áp lực; sao hóa Quyền hãm địa thì quyền không thực.
- **Hóa Khoa nhập Mệnh/Quan Lộc** (TV045): Danh tiếng và học vấn tốt, thi cử thuận lợi; hợp nghề văn hóa, giáo dục, hành chính. Phá cách: Hóa Khoa gặp sát tinh nặng, sao hóa Khoa hãm địa: danh tiếng trắc trở, học hành vất vả.
- **Hóa Kỵ nhập Mệnh** (TV046): Trọng điểm trắc trở nằm ở bản thân, tính cách và hướng đi cuộc đời; chuyên tâm bền bỉ nếu sao hóa Kỵ đắc địa có cát cứu. Phá cách: Sao hóa Kỵ đắc địa, có Hóa Khoa/Lộc hội chiếu: Kỵ giảm hung rõ; sao hóa Kỵ hãm địa gặp thêm sát tinh: hung tăng, cần thận trọng.
- **Hóa Kỵ xung chiếu Mệnh** (TV047): Trắc trở từ bên ngoài, đối tác, thị phi đối đầu; cần cát tinh tại Mệnh để chống đỡ. Phá cách: Mệnh có chính tinh đắc địa, Hóa Lộc/Khoa hội chiếu: xung Kỵ được chế; sao hóa Kỵ đắc địa thì lực xung giảm.
- **Hóa Kỵ nhập Tật Ách** (TV048): Sức khỏe cần chú ý, nên khám định kỳ; bệnh thường liên quan tính chất sao hóa Kỵ. Phá cách: Tật Ách có Thiên Lương, Hóa Khoa hội chiếu: bệnh được giải nhẹ; sao hóa Kỵ đắc địa thì bệnh nhẹ, dễ chữa.
- **Song Lộc hội chiếu** (TV049): Tài phúc mạnh, dễ phú quý; hợp tích sản và kinh doanh. Phá cách: Song Lộc gặp Không Kiếp xung phá: 'Lưỡng trùng hoa cái' — lộc bị không kiếp phá, phú hư; cần cát tinh cứu.
- **Lộc Kỵ đồng cung** (TV050): Sự việc ở cung đó cát hung lẫn lộn, thành bại xen kẽ; sao đắc địa hơn sẽ chiếm ưu thế. Phá cách: Sao hóa Lộc đắc địa, sao hóa Kỵ hãm địa: cát thắng; ngược lại hung thắng; có Hóa Khoa hội chiếu thì hòa giải.
- **Khoa Quyền Lộc củng tam phương** (TV051): Danh quyền tài song toàn, quý hiển; là một trong các quý cách mạnh nhất của Tứ Hóa. Phá cách: Ba hóa hội chiếu nhưng sao hóa đều hãm địa hoặc gặp sát tinh, Hóa Kỵ xung phá: cách giảm mạnh; thiếu một hóa thì chỉ là bán cách.
- **Nhật Nguyệt hóa Kỵ đắc địa giảm hung** (TV052): Nhật Nguyệt hóa Kỵ đắc địa: trắc trở giảm, thành nỗ lực chuyên tâm; hãm địa hóa Kỵ: tổn danh tài, cần cát cứu. Phá cách: Nhật Nguyệt hóa Kỵ hãm địa gặp thêm sát tinh: hung tăng; đắc địa mà gặp Hóa Khoa hội chiếu thì càng giảm hung.

## 4. Tam phương tứ chính (三方四正)

Tam phương tứ chính của một cung gồm bản cung, hai cung tam hợp (chi + 4, chi + 8) và cung đối (chi + 6, xung chiếu). Luận một cung phải xét cả bốn cung: 'Phân đối cung chi thể dụng, định tam hợp chi nguyên lưu' (Cốt Tủy Phú). Cung đối là thể dụng, lực xung chiếu trực tiếp; hai cung tam hợp là nguồn hội chiếu. Mệnh vô chính diệu thì mượn chính tinh cung đối (Thiên Di) để luận. Hai cung kề là giáp cung, tạo thế giáp cát hoặc giáp hung. Hàm `tam_phuong_tu_chinh` và `cac_cung_hoi_chieu` trong `tuvi_core.py` cài đặt quy tắc này.

- **Định nghĩa tam phương tứ chính** (TV053): Mọi luận đoán về một cung đều phải xét sao ở bản cung, hai cung tam hợp và cung đối. Phá cách: Chỉ xem bản cung mà bỏ qua tam phương tứ chính: kết luận thiếu căn cứ, dễ sai; đây là lỗi phương pháp, không phải phá cách của lá số.
- **Tam hợp hội chiếu cát tinh** (TV054): Cung được tam hợp cát tinh hội chiếu thì cát tăng, chính tinh phát huy tốt. Phá cách: Tam hợp cát tinh nhưng bản cung có sát tinh, Hóa Kỵ nặng: cát bị giảm; cát tinh hãm địa (Xương Khúc hóa Kỵ) thì lực yếu.
- **Tam hợp hội chiếu sát tinh** (TV055): Cung bị tam hợp sát tinh hội chiếu thì trắc trở tăng; cần cát tinh bản cung/đối cung chế hóa. Phá cách: Sát tinh đắc địa và có cát tinh chế hóa: hung giảm, có thể thành uy quyền; bản cung có chính tinh đắc địa hóa cát mạnh thì chống đỡ được.
- **Cung đối xung chiếu là thể dụng** (TV056): Sao cung đối ảnh hưởng trực tiếp, mạnh hơn hội chiếu tam hợp về tính đối đầu; cát thì trợ, hung thì xung phá. Phá cách: Cung đối vô sao (không chính tinh, không phụ tinh quan trọng): lực xung chiếu yếu, bản cung tự chủ hơn.
- **Mệnh vô chính diệu mượn đối cung** (TV057): Luận Mệnh bằng chính tinh đối cung + tam hợp; thành bại tùy sao đối cung và cát sát hội chiếu. Phá cách: Đối cung cũng vô chính diệu hoặc có sao hãm địa gặp sát tinh: cách yếu thật sự; đối cung có Tử Phủ, Nhật Nguyệt đắc địa thì phá được lời hung cổ thư.
- **Giáp cung (hai cung kề)** (TV058): Giáp cát tinh thì cung giữa được trợ; giáp sát tinh/Không Kiếp thì cung giữa bị kẹp hung. Phá cách: Chỉ một bên giáp, bên kia trống: lực giáp yếu; cung giữa có chính tinh đắc địa mạnh thì chống được giáp hung.
- **Tam hợp cục ngũ hành** (TV059): Tam hợp hợp cục sinh mệnh cục: cát tăng; khắc mệnh cục: cần cát tinh bù. Phá cách: Luận ngũ hành cục mà bỏ qua sao hội chiếu thực tế: kết luận lệch; cổ thư đặt sao hội chiếu làm chính, ngũ hành làm phụ.
- **Hội chiếu đủ bộ sao thành cách** (TV060): Đủ bộ sao hội chiếu mới thành cách trọn vẹn; thiếu sao thì kết luận phải giảm mức. Phá cách: Đủ bộ sao nhưng sao hãm địa, gặp sát tinh xung phá: cách thành mà bị phá, kết luận giảm; đây là phá cách chứ không phải thiếu cách.

## 5. Cách cục (格局)

Cách cục là tổ hợp sao thành thế đặc biệt. Mỗi cách dưới đây ghi điều kiện thành cách (trong `dieu_kien` của luật tương ứng) và điều kiện phá cách. Nguyên tắc chung của cổ thư: cách thành mà sao hãm địa hoặc bị sát tinh, Không Kiếp, Hóa Kỵ xung phá thì cách bị phá, kết luận phải giảm mức.

| Cách cục | ID | Điều kiện thành cách (tóm tắt) | Kết luận | Điều kiện phá cách |
|---|---|---|---|---|
| Quân Thần Khánh Hội | TV061 | Quân Thần Khánh Hội (君臣慶會): Tử Vi thủ Mệnh, Tả Phù Hữu Bật đồng cung hoặc hội chiếu, thêm Thiên Tướng, Vũ Khúc, Thái Âm … | Quý hiển, tài lãnh đạo và quản trị lớn, hợp vị trí đứng đầu tổ chức, chính trị, quản lý cấp cao. | Tử Vi hãm địa, thiếu Tả Hữu hội chiếu, gặp sát tinh Không Kiếp xung phá: cách không thành hoặc bị phá, chỉ còn danh hư. |
| Tử Phủ Triều Viên | TV062 | Tử Phủ Triều Viên (紫府朝垣): Tử Vi và Thiên Phủ ở cung miếu vượng hội chiếu cung Mệnh (Mệnh tại Dần Thân có Tử Phủ đối chiế… | Quý phú song toàn, địa vị và tài sản đều vững; hợp lãnh đạo, quản trị tài chính. | Tử Phủ hãm địa hoặc gặp Không Kiếp, sát tinh xung phá: triều viên bị phá, quý phú giảm; Mệnh có sát tinh nặng thì cách không trọn. |
| Cơ Nguyệt Đồng Lương cách | TV063 | Cơ Nguyệt Đồng Lương cách: Thiên Cơ, Thái Âm, Thiên Đồng, Thiên Lương hội chiếu Mệnh, đắc địa và có Hóa Lộc/Khoa, Xương … | Hợp công chức, giáo dục, hành chính; đời ổn định, phúc hậu, danh tiếng văn nhã. | Bốn sao hãm địa, gặp sát tinh Hóa Kỵ xung phá: cách phá, chỉ còn an phận trì trệ; Thái Âm hãm địa thì tài phúc giảm rõ. |
| Sát Phá Tham cách | TV064 | Sát Phá Tham cách: Thất Sát, Phá Quân, Tham Lang hội chiếu Mệnh đắc địa, có Hóa Quyền/Lộc: cách khai sáng, cạnh tranh, h… | Khả năng khai sáng, cạnh tranh mạnh; thành tựu lớn sau biến động, hợp xuất ngoại lập nghiệp. | Ba sao hãm địa gặp Kình Đà Hỏa Linh Không Kiếp: cách phá thành phá tán, hình thương; thiếu Hóa Quyền/Lộc thì khó tụ thành tựu. |
| Lộc Mã giao trì cách | TV065 | Lộc Mã giao trì cách: Thiên Mã gặp Lộc Tồn hoặc Hóa Lộc đồng cung/hội chiếu tam phương Mệnh, không bị Không Kiếp xung ph… | Tài lộc phát nhờ di chuyển, xuất ngoại, kinh doanh xa; càng động càng phát. | Mã gặp Không Kiếp: 'Mã lạc không vong' — bôn ba không tụ tài, cách phá; Mã gặp Hóa Kỵ xung chiếu cũng giảm phát. |
| Hỏa Tham cách | TV066 | Hỏa Tham cách (Hỏa quý cách): Tham Lang đắc địa (Thìn Tuất Sửu Mùi, Tý Ngọ) gặp Hỏa Tinh đồng cung/hội chiếu Mệnh: phát … | Phát đạt nhanh, giàu có và uy quyền đến bất ngờ; hợp kinh doanh, đầu tư, nghề cạnh tranh. | Tham Lang hãm địa gặp Hỏa Tinh: phát bạo thành họa, nóng vội phá tài; gặp thêm sát tinh, Hóa Kỵ thì cách phá, dễ tai họa bất ngờ. |
| Linh Tham cách | TV067 | Linh Tham cách: Tham Lang đắc địa gặp Linh Tinh đồng cung/hội chiếu Mệnh: tương tự Hỏa Tham nhưng phát chậm và âm ỉ hơn,… | Phát đạt lớn, có uy quyền; thành tựu đến sau tích lũy, bền hơn Hỏa Tham. | Tham Lang hãm địa gặp Linh Tinh: âm họa, trắc trở bất ngờ; gặp sát tinh Hóa Kỵ thì cách phá. |
| Mệnh Vô Chính Diệu cách | TV068 | Mệnh Vô Chính Diệu: cung Mệnh không có chính tinh; luận bằng sao đối cung và tam hợp; thành cách khi đối cung có chính t… | Thành bại tùy sao đối cung: đối cung mạnh cát thì thành cách, yếu hung thì trắc trở; hợp nghề linh hoạt, mượn lực bên ngoài. | Đối cung cũng vô chính diệu hoặc sao hãm địa gặp sát tinh, Không Kiếp giáp Mệnh: cách yếu thật sự, cô độc trắc trở. |
| Cự Cơ Mão Dậu cách | TV069 | Cự Cơ Mão Dậu cách: Cự Môn và Thiên Cơ đồng cung tại Mão hoặc Dậu thủ Mệnh: cách quý về văn chương, mưu lược, cổ thư: 'C… | Quý hiển nhờ mưu lược và ngôn ngữ; hợp chính trị, ngoại giao, giáo dục, tư vấn. | Cự Cơ Mão Dậu gặp sát tinh, Hóa Kỵ: mưu lược thành thị phi, 'Cơ Cự' tại Thân cung cổ thư chê phá cách; thiếu cát hóa thì quý giảm. |
| Nhật Lệ Trung Thiên cách | TV070 | Nhật Lệ Trung Thiên cách: Thái Dương thủ Mệnh tại Ngọ (miếu địa sáng nhất): cổ thư: 'Thái Dương cư Ngọ, vị chi Nhật Lệ T… | Quý hiển, quyền lực và danh tiếng lớn; hợp lãnh đạo, vị trí công chúng. | Thái Dương tại Ngọ gặp Hóa Kỵ (can Giáp), sát tinh xung phá: quyền quý giảm, lao tâm; sinh ban đêm thì sáng giảm một phần. |
| Nguyệt Lãng Thiên Môn cách | TV071 | Nguyệt Lãng Thiên Môn cách: Thái Âm thủ Mệnh tại Hợi (sáng nhất về đêm, 'Nguyệt lạc Hợi cung'): cổ thư: 'Nguyệt lãng thi… | Phú quý thanh nhã, danh tiếng tốt; hợp văn hóa, tài chính, bất động sản. | Thái Âm tại Hợi gặp Hóa Kỵ, sát tinh: phú quý giảm; sinh ban ngày thì sáng giảm, cần cát tinh bù. |
| Thạch Trung Ẩn Ngọc cách | TV072 | Thạch Trung Ẩn Ngọc cách: Cự Môn thủ Mệnh tại Tý hoặc Ngọ: ngọc ẩn trong đá — tài năng kín đáo, phát muộn mà quý, cổ thư… | Tài năng kín đáo, phát muộn mà bền quý; hợp nghiên cứu, giáo dục, nghề chuyên môn sâu. | Cự Môn Tý Ngọ gặp Hóa Kỵ, sát tinh: ngọc không lộ, thị phi che tài; thiếu cát hóa thì chỉ là tiềm năng chưa phát. |
| Phủ Tướng Triều Viên cách | TV073 | Phủ Tướng Triều Viên cách: Thiên Phủ và Thiên Tướng hội chiếu Mệnh (điển hình: Mệnh vô chính diệu, Phủ cư Quan Lộc, Tướn… | Phú quý, gia đình sung túc, sự nghiệp và tài sản đều vững; hợp quản lý, tài chính. | Phủ Tướng gặp Không Kiếp, sát tinh xung phá: kho trống ấn hư, cách phá; Tướng bị giáp Kình Đà/Liêm Trinh thì giảm quý. |
| Thất Sát Triều Đẩu cách | TV074 | Thất Sát Triều Đẩu cách: Thất Sát thủ Mệnh tại Dần Thân Tý Ngọ, đối cung có Tử Vi (Thất Sát triều về Tử Vi - Bắc Đẩu): c… | Tước lộc vinh hiển, uy quyền lớn; hợp quân sự, lãnh đạo, quản trị cấp cao. | Thất Sát hãm địa gặp sát tinh, đối cung Tử Vi yếu hoặc gặp Không Kiếp: cách phá, uy quyền thành hình thương. |
| Nhật Nguyệt Tịnh Minh cách | TV075 | Nhật Nguyệt Tịnh Minh cách: Thái Dương và Thái Âm đều đắc địa hội chiếu Mệnh (Dương tại Dần–Ngọ, Âm tại Dậu–Sửu): cổ thư… | Danh vị và tài lộc song toàn, quý phú đều có; hợp vị trí công chúng và quản lý tài chính. | Một trong hai sao hãm địa hoặc hóa Kỵ: tịnh minh thành bán cách; cả hai hãm địa là phản bối, cách phá hoàn toàn. |
| Minh Châu Xuất Hải cách | TV076 | Minh Châu Xuất Hải cách: Mệnh tại Mùi vô chính diệu, Thái Dương tại Mão, Thái Âm tại Hợi cùng hội chiếu: ngọc minh châu … | Quý hiển thanh nhã, danh tiếng và tài lộc đều tốt; hợp văn hóa, giáo dục, vị trí thanh quý. | Mệnh Mùi gặp sát tinh, Nhật Nguyệt bị Hóa Kỵ xung phá: minh châu bị che, cách phá; Mệnh Mùi có chính tinh khác thì không phải cách này. |

## 6. Mười hai cung

Thứ tự 12 cung tính nghịch từ cung Mệnh: Mệnh, Huynh Đệ, Phu Thê, Tử Tức, Tài Bạch, Tật Ách, Thiên Di, Nô Bộc, Quan Lộc, Điền Trạch, Phúc Đức, Phụ Mẫu. Luận từng cung phải xét sao thủ cung cộng tam phương tứ chính của cung đó.

- **Cung Mệnh** (TV077): Cung Mệnh (命宮) chủ bản thân, tính cách, tướng mạo, hướng đi cuộc đời và nền tảng phú quý thọ yểu; là cung gốc để luận toàn lá số, cổ thư: 'Lập mệnh khả tri quý tiện, an thân tiện hiểu căn cơ'. Chính tinh thủ Mệnh định tính cách cốt lõi, tam phương tứ chính định mức thành tựu. Kết luận: Tính cách và nền tảng cuộc đời do chính tinh Mệnh + tam phương tứ chính quyết định. Phá cách: Mệnh vô chính diệu mà đối cung yếu, Mệnh gặp sát tinh Hóa Kỵ nặng: nền tảng trắc trở, cần xem Thân cung và đại hạn cứu giải.
- **Cung Huynh Đệ** (TV078): Cung Huynh Đệ (兄弟) chủ anh chị em, bạn bè thân thiết, đồng nghiệp ngang hàng và khả năng hợp tác; cát tinh hội chiếu thì anh em hòa thuận, có trợ lực; sát tinh, Hóa Kỵ thì anh em bất hòa, tranh chấp. Kết luận: Quan hệ anh em, bạn bè và hợp tác ngang hàng tốt xấu theo cát sát hội chiếu cung này. Phá cách: Huynh Đệ gặp Cự Môn hãm, sát tinh Hóa Kỵ: anh em thị phi, tranh chấp tài sản; cổ thư: 'Cự đáo nhị cung, tất thị huynh đệ vô nghĩa' khi Cự Môn hãm tại Huynh Đệ.
- **Cung Phu Thê** (TV079): Cung Phu Thê (夫妻) chủ hôn nhân, vợ/chồng, tình cảm đôi lứa; cát tinh (Thái Âm, Thiên Đồng, Thiên Tướng, Hóa Lộc/Khoa) hội chiếu thì hôn nhân hòa thuận; sát tinh, Hóa Kỵ, đào hoa tinh hãm địa thì tình cảm trắc trở, dễ ly hợp. Kết luận: Hôn nhân hòa thuận hay trắc trở theo sao thủ Phu Thê và tam phương tứ chính của nó; đối cung Quan Lộc cũng ảnh hưởng (sự nghiệp - hôn nhân tương hỗ). Phá cách: Phu Thê gặp Thất Sát, Phá Quân hãm, Hóa Kỵ, Không Kiếp: hôn nhân trắc trở, dễ chia ly; cổ thư: 'Sát lâm tam vị, định nhiên thê tử bất hòa'.
- **Cung Tử Tức** (TV080): Cung Tử Tức (子女) chủ con cái, hậu duệ, học trò, cấp dưới và khả năng sinh sản, sáng tạo; cát tinh hội chiếu thì con cái hiếu thuận, có thành tựu; sát tinh, Hóa Kỵ thì con cái trắc trở, khó nuôi hoặc bất hòa. Kết luận: Con cái và hậu duệ tốt xấu theo cát sát cung Tử Tức; cũng phản ánh khả năng đào tạo, dẫn dắt người khác. Phá cách: Tử Tức gặp Kình Dương, sát tinh, Hóa Kỵ: cổ thư: 'Hình sát thủ tử cung, tử nan phụng lão'; gặp Không Kiếp thì duyên con mỏng.
- **Cung Tài Bạch** (TV081): Cung Tài Bạch (財帛) chủ tiền tài, cách kiếm tiền, quản lý tài chính và nguồn thu; Vũ Khúc, Thiên Phủ, Thái Âm đắc địa, Hóa Lộc, Lộc Tồn hội chiếu thì giàu có; Không Kiếp, Hóa Kỵ, sát tinh thì hao tài, tụ tán thất thường. Kết luận: Khả năng kiếm tiền và giữ tiền theo sao Tài Bạch + tam phương (Mệnh, Quan Lộc, Phúc Đức hội chiếu Tài). Phá cách: Tài Bạch gặp Địa Không Địa Kiếp, Hóa Kỵ xung chiếu: 'Chư hung chiếu tài bạch, tụ tán vô thường' — tài đến rồi đi.
- **Cung Tật Ách** (TV082): Cung Tật Ách (疾厄) chủ sức khỏe, bệnh tật, tai nạn và thể chất; Thiên Lương, Hóa Khoa hội chiếu thì bệnh nhẹ dễ giải; sát tinh, Hóa Kỵ, Cự Môn ám tinh thì bệnh tật, tai nạn cần chú ý; bệnh cụ thể theo tính chất sao thủ Tật Ách. Kết luận: Sức khỏe và nguy cơ bệnh tật theo cát sát Tật Ách; nên dùng để nhắc khám sức khỏe, không thay thế chẩn đoán y khoa. Phá cách: Tật Ách gặp Kình Đà Hỏa Linh, Hóa Kỵ nặng: bệnh nặng, tai nạn; cổ thư: 'Dương Đà thủ tật ách, nhãn mục hôn manh' là lời cổ theo sao cụ thể.
- **Cung Thiên Di** (TV083): Cung Thiên Di (遷移) chủ ra ngoài, di chuyển, môi trường bên ngoài, quan hệ xã hội và đối tác; là cung đối của Mệnh nên ảnh hưởng trực tiếp tới Mệnh; cát tinh hội chiếu thì ra ngoài gặp quý nhân, sát tinh thì tai nạn di chuyển, thị phi bên ngoài. Kết luận: Vận ra ngoài, di chuyển và quan hệ xã hội tốt xấu theo sao Thiên Di; Thiên Di mạnh cát thì hợp lập nghiệp xa nhà. Phá cách: Thiên Di gặp sát tinh, Hóa Kỵ xung chiếu Mệnh: trắc trở bên ngoài, tai nạn di chuyển; cổ thư: 'Hỏa Linh đáo thiên di, trường đồ tịch mịch'.
- **Cung Nô Bộc** (TV084): Cung Nô Bộc (奴僕, nay gọi Giao Hữu) chủ bạn bè, cấp dưới, nhân viên, đối tác cấp dưới và người giúp việc; cát tinh hội chiếu thì có trợ lực từ cấp dưới; sát tinh thì cấp dưới phản trắc, khó quản; cổ thư: 'Ác tinh ứng bát cung, nô bộc hữu trợ' — sát tinh tại Nô Bộc đôi khi lại hợp quản người cứng rắn. Kết luận: Quan hệ cấp dưới, bạn bè và khả năng dùng người theo cát sát cung Nô Bộc. Phá cách: Nô Bộc gặp Hóa Kỵ, sát tinh nặng: cấp dưới bất hòa, bị phản; Lộc Tồn tại Nô Bộc cổ thư chê 'Lộc cư nô bộc túng hữu quan dã bôn trì'.
- **Cung Quan Lộc** (TV085): Cung Quan Lộc (官祿) chủ sự nghiệp, nghề nghiệp, địa vị công danh; Tử Vi, Thiên Phủ, Thái Dương đắc địa, Hóa Quyền/Khoa/Lộc hội chiếu thì công danh hiển đạt; sát tinh Hóa Kỵ thì sự nghiệp trắc trở, thị phi công việc. Kết luận: Sự nghiệp và công danh theo sao Quan Lộc + tam phương (Mệnh, Tài Bạch hội chiếu Quan). Phá cách: Quan Lộc gặp Liêm Trinh sát tinh: cổ thư: 'Hình sát đồng Liêm Trinh ư quan lộc, gia nữu nan đào' — vướng pháp lý công việc; gặp Không Kiếp thì sự nghiệp hư hao.
- **Cung Điền Trạch** (TV086): Cung Điền Trạch (田宅) chủ nhà cửa, bất động sản, tài sản cố định và môi trường sống gia đình; Thiên Phủ, Thái Âm, Lộc Tồn, Hóa Lộc hội chiếu thì nhà đất dồi dào; Phá Quân, Không Kiếp thì nhà đất biến động, 'tiên phá hậu thành'. Kết luận: Nhà đất và tài sản cố định theo cát sát Điền Trạch; hợp tích sản bất động sản khi cát tinh hội chiếu. Phá cách: Điền Trạch gặp Phá Quân hãm, Không Kiếp: nhà đất hao tán, chuyển nhà nhiều; cổ thư: 'Điền trạch ngộ Phá Quân, tiên phá hậu thành'.
- **Cung Phúc Đức** (TV087): Cung Phúc Đức (福德) chủ phúc khí, hưởng thụ tinh thần, thọ yểu và phúc phần tổ tiên; cổ thư xếp Phúc Đức là cung xem đầu tiên sau Mệnh: 'Đệ nhất tiên khán Phúc Đức'; Thiên Đồng, Thiên Lương, Thái Âm đắc địa hội chiếu thì phúc thọ song toàn; Không Kiếp sát tinh thì phúc mỏng, bôn ba. Kết luận: Phúc khí, thọ và chất lượng đời sống tinh thần theo cát sát Phúc Đức; Phúc Đức mạnh thì cứu giải được nhiều hung của Mệnh. Phá cách: Phúc Đức gặp Không Kiếp: 'Phúc Đức ngộ Không Kiếp, bôn tẩu vô lực'; gặp sát tinh Hóa Kỵ nặng thì phúc thọ giảm.
- **Cung Phụ Mẫu** (TV088): Cung Phụ Mẫu (父母) chủ cha mẹ, trưởng bối, cấp trên và giấy tờ văn thư (tương thông cung văn thư); Thái Dương chủ cha, Thái Âm chủ mẹ; cát tinh hội chiếu thì cha mẹ phúc hậu, được trưởng bối trợ giúp; sát tinh Hóa Kỵ thì khắc cha mẹ, thị phi với cấp trên, trắc trở văn thư. Kết luận: Quan hệ cha mẹ, trưởng bối, cấp trên và văn thư theo cát sát Phụ Mẫu; Nhật Nguyệt đắc địa thì cha mẹ phúc thọ. Phá cách: Phụ Mẫu gặp sát tinh, Hóa Kỵ: cổ thư: 'Hung tinh hội ư phụ mẫu thiên di, hình thương phá tổ'; Xương Khúc hóa Kỵ tại Phụ Mẫu thì văn thư trắc trở.

## 7. Hạn: đại hạn, tiểu hạn, lưu niên (大限 / 流年)

- **Đại hạn**: khởi tại cung Mệnh, mỗi hạn 10 năm, tuổi khởi bằng số cục (Thủy 2, Mộc 3, Kim 4, Thổ 5, Hỏa 6; tuổi mụ). Dương Nam, Âm Nữ đi thuận; Âm Nam, Dương Nữ đi nghịch. Can của cung đại hạn (ngũ hổ độn) cho Tứ Hóa đại hạn.
- **Tiểu hạn**: khởi theo tam hợp chi năm sinh (Dần Ngọ Tuất → Thìn; Thân Tý Thìn → Tuất; Tỵ Dậu Sửu → Mùi; Hợi Mão Mùi → Sửu), nam thuận nữ nghịch, mỗi tuổi một cung.
- **Lưu niên**: cung lưu niên trùng địa chi năm lưu niên (Thái Tuế nhập cung đó); Tứ Hóa lưu niên theo can năm lưu niên; Lưu Lộc Tồn/Kình/Đà theo can lưu niên; vòng Thái Tuế 12 sao hạn bổ sung luận năm.
- **Luận hạn**: hợp ba lớp đại hạn – tiểu hạn – lưu niên; mệnh – thân – hạn tương hỗ. Hạn gặp Không Kiếp, sát tinh, Hóa Kỵ là trọng điểm trắc trở; hạn gặp Lộc Quyền Khoa là giai đoạn phát đạt.

- **Khởi đại hạn theo cục và âm dương nam nữ** (TV089): Xác định được cung đại hạn và khoảng tuổi của từng hạn 10 năm; luận hạn phải kết hợp sao bản mệnh tại cung hạn và Tứ Hóa đại hạn. Phá cách: Tính sai hướng thuận nghịch (nhầm âm dương can năm hoặc giới tính) hoặc sai cục: toàn bộ chuỗi đại hạn lệch; đây là lỗi kỹ thuật, phải kiểm bằng code.
- **Đại hạn gặp Hóa Lộc/Tứ Hóa đại hạn** (TV090): Đại hạn có Lộc Quyền Khoa hội chiếu thì thập niên đó phát đạt về tài, quyền, danh tương ứng. Phá cách: Tứ Hóa đại hạn gặp Hóa Kỵ đại hạn xung chiếu, sát tinh bản mệnh tại cung hạn: phát đạt giảm, trắc trở tăng; phải xem cả sao lưu niên cùng năm.
- **Đại hạn gặp Hóa Kỵ/sát tinh** (TV091): Thập niên hạn đó nhiều trắc trở; mức độ tùy chính tinh cung hạn đắc địa hay hãm địa và cát tinh cứu giải. Phá cách: Cung hạn có chính tinh đắc địa, Hóa Khoa/Lộc đại hạn hội chiếu: trắc trở giảm rõ; sát tinh đắc địa được chế hóa thì thành thử thách có ích.
- **Tiểu hạn khởi theo tam hợp năm sinh** (TV092): Xác định cung tiểu hạn từng tuổi; luận năm phải kết hợp tiểu hạn + lưu niên + đại hạn (tam hạn). Phá cách: Nhầm cung khởi theo tam hợp năm sinh hoặc nhầm hướng nam nữ: tiểu hạn lệch toàn bộ; phải kiểm bằng code.
- **Lưu niên Thái Tuế** (TV093): Năm lưu niên cát hung theo sao tại cung Thái Tuế + Tứ Hóa lưu niên + quan hệ với đại hạn, tiểu hạn. Phá cách: Chỉ xem lưu niên mà bỏ đại hạn/tiểu hạn: kết luận năm thiếu căn cứ; Thái Tuế nhập cung có sát tinh nặng mà đại hạn đang tốt thì hung giảm.
- **Lưu Lộc lưu Kỵ và sao lưu** (TV094): Năm có lưu Lộc hội hạn: tài phúc thuận; lưu Kỵ nhập/xung hạn: trắc trở, cần thận trọng phương diện cung bị Kỵ. Phá cách: Lưu Lộc gặp Không Kiếp bản mệnh tại cung lưu: lộc bị phá; lưu Kỵ mà đại hạn đang cát mạnh: hung giảm, chỉ là trắc trở nhỏ.
- **Tam hạn tương hợp (đại hạn, tiểu hạn, lưu niên)** (TV095): Ứng kỳ năm cụ thể chỉ kết luận khi đại hạn, tiểu hạn, lưu niên cùng chỉ một hướng; lệch hướng thì kết luận giảm mức. Phá cách: Chỉ một lớp hạn cát/hung mà kết luận tuyệt đối cho năm đó: sai phương pháp; phải ghi rõ lớp nào cát lớp nào hung.
- **Hạn gặp Không Kiếp** (TV096): Giai đoạn hạn Không Kiếp: tài lộc và sự nghiệp dễ hư hao, cần phòng thủ, tránh đầu tư mạo hiểm. Phá cách: Cung hạn Không Kiếp có chính tinh đắc địa hóa Lộc/Quyền, cát tinh hội chiếu: hao giảm, có thể thành chuyển hướng nghề nghiệp tốt; Không Kiếp tại Mão Dậu có cát tinh thì nhẹ hơn.
- **Hạn tốt xấu theo mệnh thân hạn tương hỗ** (TV097): Kết luận hạn phải đặt trong tương quan mệnh - thân - hạn; không luận hạn tách rời nền mệnh. Phá cách: Luận một đại hạn hung mà bỏ qua mệnh thân mạnh cát: kết luận quá nặng; ngược lại mệnh yếu mà hạn cát cũng không thành đại phát.
- **Thái Tuế và vòng sao hạn** (TV098): Sao hạn Thái Tuế bổ sung luận năm: cung có Tang Môn/Bạch Hổ/Quan Phù lưu niên thì phương diện đó cần thận trọng; Long Đức/Phúc Đức lưu niên thì có giải cứu. Phá cách: Vòng Thái Tuế là lớp phụ: chỉ dùng sao hạn mà bỏ sao bản mệnh và Tứ Hóa lưu niên thì kết luận lệch; sao hạn hung mà cung đó bản mệnh cát mạnh thì hung giảm.

## 8. Danh mục luật

Tổng số luật: 98. Theo nhóm: cach_cuc 16, chinh_tinh 22, cung 12, han 10, phu_tinh 16, tam_phuong 8, tu_hoa 14. Kiểm định được bằng code: 90. Đã đối chiếu bản văn: 94; diễn giải kiến thức chung: 4.

| ID | Nhóm | Tên luật | Lĩnh vực | Nguồn tin cậy | Code |
|---|---|---|---|---|---|
| TV001 | chinh_tinh | Tử Vi thủ Mệnh | sự nghiệp | da_doi_chieu | có |
| TV002 | chinh_tinh | Thiên Cơ thủ Mệnh | tính cách | da_doi_chieu | có |
| TV003 | chinh_tinh | Thái Dương thủ Mệnh | sự nghiệp | da_doi_chieu | có |
| TV004 | chinh_tinh | Vũ Khúc thủ Mệnh | tài lộc | da_doi_chieu | có |
| TV005 | chinh_tinh | Thiên Đồng thủ Mệnh | tính cách | da_doi_chieu | có |
| TV006 | chinh_tinh | Liêm Trinh thủ Mệnh | tính cách | da_doi_chieu | có |
| TV007 | chinh_tinh | Thiên Phủ thủ Mệnh | tài lộc | da_doi_chieu | có |
| TV008 | chinh_tinh | Thái Âm thủ Mệnh | tài lộc | da_doi_chieu | có |
| TV009 | chinh_tinh | Tham Lang thủ Mệnh | tính cách | da_doi_chieu | có |
| TV010 | chinh_tinh | Cự Môn thủ Mệnh | tính cách | da_doi_chieu | có |
| TV011 | chinh_tinh | Thiên Tướng thủ Mệnh | sự nghiệp | da_doi_chieu | có |
| TV012 | chinh_tinh | Thiên Lương thủ Mệnh | thọ | da_doi_chieu | có |
| TV013 | chinh_tinh | Thất Sát thủ Mệnh | sự nghiệp | da_doi_chieu | có |
| TV014 | chinh_tinh | Phá Quân thủ Mệnh | sự nghiệp | da_doi_chieu | có |
| TV015 | chinh_tinh | Tử Phủ đồng cung | sự nghiệp | da_doi_chieu | có |
| TV016 | chinh_tinh | Tử Tướng đồng cung/đối chiếu | sự nghiệp | da_doi_chieu | có |
| TV017 | chinh_tinh | Cơ Nguyệt Đồng Lương hội chiếu | sự nghiệp | da_doi_chieu | có |
| TV018 | chinh_tinh | Sát Phá Tham hội chiếu | sự nghiệp | da_doi_chieu | có |
| TV019 | chinh_tinh | Cự Nhật đồng cung/đối chiếu | sự nghiệp | da_doi_chieu | có |
| TV020 | chinh_tinh | Nhật Nguyệt đồng cung | sự nghiệp | da_doi_chieu | có |
| TV021 | chinh_tinh | Nhật Nguyệt phản bối | sự nghiệp | da_doi_chieu | có |
| TV022 | chinh_tinh | Vũ Tham đồng cung | tài lộc | da_doi_chieu | có |
| TV023 | phu_tinh | Tả Phù Hữu Bật hội chiếu Mệnh | sự nghiệp | da_doi_chieu | có |
| TV024 | phu_tinh | Tả Hữu giáp Mệnh | sự nghiệp | da_doi_chieu | có |
| TV025 | phu_tinh | Văn Xương Văn Khúc hội chiếu Mệnh | sự nghiệp | da_doi_chieu | có |
| TV026 | phu_tinh | Thiên Khôi Thiên Việt hội chiếu Mệnh | sự nghiệp | da_doi_chieu | có |
| TV027 | phu_tinh | Lộc Tồn thủ Mệnh/Tài Bạch | tài lộc | da_doi_chieu | có |
| TV028 | phu_tinh | Thiên Mã hội Lộc (Lộc Mã giao trì) | tài lộc | da_doi_chieu | có |
| TV029 | phu_tinh | Kình Dương đắc địa | sự nghiệp | da_doi_chieu | có |
| TV030 | phu_tinh | Kình Dương hãm địa thủ Mệnh | sức khỏe | da_doi_chieu | có |
| TV031 | phu_tinh | Đà La thủ Mệnh/Tật Ách | sức khỏe | da_doi_chieu | có |
| TV032 | phu_tinh | Hỏa Tinh Linh Tinh hội chiếu Mệnh | sự nghiệp | da_doi_chieu | có |
| TV033 | phu_tinh | Địa Không Địa Kiếp giáp Mệnh | sự nghiệp | da_doi_chieu | có |
| TV034 | phu_tinh | Địa Không Địa Kiếp thủ Tài Bạch | tài lộc | da_doi_chieu | có |
| TV035 | phu_tinh | Xương Khúc hóa Kỵ | sự nghiệp | da_doi_chieu | có |
| TV036 | phu_tinh | Lộc Tồn bị Kình Đà giáp | tài lộc | da_doi_chieu | có |
| TV037 | phu_tinh | Thiên Mã thủ Mệnh/Thiên Di | sự nghiệp | da_doi_chieu | có |
| TV038 | phu_tinh | Sát tinh đắc địa chế hóa | sự nghiệp | da_doi_chieu | không |
| TV039 | tu_hoa | Hóa Lộc chủ phúc tài | tài lộc | da_doi_chieu | không |
| TV040 | tu_hoa | Hóa Quyền chủ quyền lực | sự nghiệp | da_doi_chieu | không |
| TV041 | tu_hoa | Hóa Khoa chủ danh tiếng | sự nghiệp | da_doi_chieu | không |
| TV042 | tu_hoa | Hóa Kỵ chủ chấp trước trắc trở | tính cách | da_doi_chieu | không |
| TV043 | tu_hoa | Hóa Lộc nhập Mệnh/Tài/Quan | tài lộc | da_doi_chieu | có |
| TV044 | tu_hoa | Hóa Quyền nhập Mệnh/Quan Lộc | tài lộc | da_doi_chieu | có |
| TV045 | tu_hoa | Hóa Khoa nhập Mệnh/Quan Lộc | tài lộc | da_doi_chieu | có |
| TV046 | tu_hoa | Hóa Kỵ nhập Mệnh | sự nghiệp | da_doi_chieu | có |
| TV047 | tu_hoa | Hóa Kỵ xung chiếu Mệnh | sự nghiệp | dien_giai | có |
| TV048 | tu_hoa | Hóa Kỵ nhập Tật Ách | sức khỏe | da_doi_chieu | có |
| TV049 | tu_hoa | Song Lộc hội chiếu | tài lộc | da_doi_chieu | có |
| TV050 | tu_hoa | Lộc Kỵ đồng cung | tài lộc | dien_giai | có |
| TV051 | tu_hoa | Khoa Quyền Lộc củng tam phương | tài lộc | da_doi_chieu | có |
| TV052 | tu_hoa | Nhật Nguyệt hóa Kỵ đắc địa giảm hung | sự nghiệp | dien_giai | có |
| TV053 | tam_phuong | Định nghĩa tam phương tứ chính | sự nghiệp | da_doi_chieu | có |
| TV054 | tam_phuong | Tam hợp hội chiếu cát tinh | sự nghiệp | da_doi_chieu | có |
| TV055 | tam_phuong | Tam hợp hội chiếu sát tinh | sự nghiệp | da_doi_chieu | có |
| TV056 | tam_phuong | Cung đối xung chiếu là thể dụng | sự nghiệp | da_doi_chieu | có |
| TV057 | tam_phuong | Mệnh vô chính diệu mượn đối cung | tính cách | da_doi_chieu | có |
| TV058 | tam_phuong | Giáp cung (hai cung kề) | sự nghiệp | da_doi_chieu | có |
| TV059 | tam_phuong | Tam hợp cục ngũ hành | sự nghiệp | dien_giai | có |
| TV060 | tam_phuong | Hội chiếu đủ bộ sao thành cách | sự nghiệp | da_doi_chieu | không |
| TV061 | cach_cuc | Quân Thần Khánh Hội | sự nghiệp | da_doi_chieu | có |
| TV062 | cach_cuc | Tử Phủ Triều Viên | sự nghiệp | da_doi_chieu | có |
| TV063 | cach_cuc | Cơ Nguyệt Đồng Lương cách | sự nghiệp | da_doi_chieu | có |
| TV064 | cach_cuc | Sát Phá Tham cách | sự nghiệp | da_doi_chieu | có |
| TV065 | cach_cuc | Lộc Mã giao trì cách | tài lộc | da_doi_chieu | có |
| TV066 | cach_cuc | Hỏa Tham cách | tài lộc | da_doi_chieu | có |
| TV067 | cach_cuc | Linh Tham cách | tài lộc | da_doi_chieu | có |
| TV068 | cach_cuc | Mệnh Vô Chính Diệu cách | tính cách | da_doi_chieu | có |
| TV069 | cach_cuc | Cự Cơ Mão Dậu cách | sự nghiệp | da_doi_chieu | có |
| TV070 | cach_cuc | Nhật Lệ Trung Thiên cách | sự nghiệp | da_doi_chieu | có |
| TV071 | cach_cuc | Nguyệt Lãng Thiên Môn cách | sự nghiệp | da_doi_chieu | có |
| TV072 | cach_cuc | Thạch Trung Ẩn Ngọc cách | sự nghiệp | da_doi_chieu | có |
| TV073 | cach_cuc | Phủ Tướng Triều Viên cách | sự nghiệp | da_doi_chieu | có |
| TV074 | cach_cuc | Thất Sát Triều Đẩu cách | sự nghiệp | da_doi_chieu | có |
| TV075 | cach_cuc | Nhật Nguyệt Tịnh Minh cách | sự nghiệp | da_doi_chieu | có |
| TV076 | cach_cuc | Minh Châu Xuất Hải cách | sự nghiệp | da_doi_chieu | có |
| TV077 | cung | Cung Mệnh | tính cách | da_doi_chieu | có |
| TV078 | cung | Cung Huynh Đệ | tính cách | da_doi_chieu | có |
| TV079 | cung | Cung Phu Thê | hôn nhân | da_doi_chieu | có |
| TV080 | cung | Cung Tử Tức | hôn nhân | da_doi_chieu | có |
| TV081 | cung | Cung Tài Bạch | tài lộc | da_doi_chieu | có |
| TV082 | cung | Cung Tật Ách | sức khỏe | da_doi_chieu | có |
| TV083 | cung | Cung Thiên Di | sự nghiệp | da_doi_chieu | có |
| TV084 | cung | Cung Nô Bộc | sự nghiệp | da_doi_chieu | có |
| TV085 | cung | Cung Quan Lộc | sự nghiệp | da_doi_chieu | có |
| TV086 | cung | Cung Điền Trạch | tài lộc | da_doi_chieu | có |
| TV087 | cung | Cung Phúc Đức | thọ | da_doi_chieu | có |
| TV088 | cung | Cung Phụ Mẫu | tính cách | da_doi_chieu | có |
| TV089 | han | Khởi đại hạn theo cục và âm dương nam nữ | sự nghiệp | da_doi_chieu | có |
| TV090 | han | Đại hạn gặp Hóa Lộc/Tứ Hóa đại hạn | tài lộc | da_doi_chieu | có |
| TV091 | han | Đại hạn gặp Hóa Kỵ/sát tinh | sự nghiệp | da_doi_chieu | có |
| TV092 | han | Tiểu hạn khởi theo tam hợp năm sinh | sự nghiệp | da_doi_chieu | có |
| TV093 | han | Lưu niên Thái Tuế | sự nghiệp | da_doi_chieu | có |
| TV094 | han | Lưu Lộc lưu Kỵ và sao lưu | tài lộc | da_doi_chieu | có |
| TV095 | han | Tam hạn tương hợp (đại hạn, tiểu hạn, lưu niên) | sự nghiệp | da_doi_chieu | không |
| TV096 | han | Hạn gặp Không Kiếp | sự nghiệp | da_doi_chieu | có |
| TV097 | han | Hạn tốt xấu theo mệnh thân hạn tương hỗ | sự nghiệp | da_doi_chieu | không |
| TV098 | han | Thái Tuế và vòng sao hạn | sự nghiệp | da_doi_chieu | có |

Chi tiết đầy đủ từng luật (phát biểu, điều kiện logic, kết luận, điều kiện phá, nguồn, mã giả) nằm trong `rules.json`. Cách áp dụng trên lá số minh họa ở `DEMO_AP_DUNG.md`.
