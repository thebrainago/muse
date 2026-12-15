# NOTES — J0068 kiểm kê nguồn và nhật ký gộp lý thuyết ba môn lõi

## Preflight và nguồn đọc

- Khóa đọc muse-inbox và khóa đẩy muse04 là deploy key riêng của muse04, thuộc luồng khóa chủ việc đã duyệt; giá trị khóa không ghi vào file nộp.
- Preflight gist, ssh.github.com cổng 443 và github.com đã dùng thành công trong phiên làm việc này: tải khóa từ gist, pull muse-inbox và push các job trước đều qua được.
- Clone HTTPS repo công khai thebrainago/muse thành /work/muse_ro theo đề bị gián đoạn do restart phiên, nên dùng bản clone sẵn /work/muse của cùng repo để đọc runs/.
- Commit của /work/muse khi kiểm kê: 56e030a825c808f6016f43eb458eb9fe98594338. Mọi số kiểm kê dưới đây chốt tại commit này; job nộp sau commit đó không nằm trong bảng.
- Đọc khung trong muse-inbox khung/: TUA_PHAP_KHUNG.md, THUC_CHIEN_CHUAN.md và các mẫu thực chiến Kỳ Môn, chiêm tinh.
- Mỗi thư mục runs đọc MANIFEST.json trước, đối chiếu SUMMARY.md hoặc INDEX.md; sách và phạm vi trang lấy từ trường inputs của manifest, trạng thái lấy từ trường status.
- Phân môn theo môn chính của job: sách một môn xếp môn đó; đề thực chiến một môn xếp môn đó kèm nhãn thực chiến; đề ba môn xếp liên môn; trading và soát code xếp khác.
- Dùng hay chưa dùng xét theo phạm vi J0068 gộp lý thuyết chung ba môn lõi Manh Phái, Kỳ Môn, Vedic; ngoài phạm vi thì ghi chưa dùng kèm lý do, không xóa khỏi kiểm kê.
- Quy tắc trong ba file lý thuyết giữ job, sách và trang PDF; mâu thuẫn đặt cạnh nhau; ca thật tách khỏi công thức sách và cấu hình; không bịa ca, không bịa trang.
- Chỉ ghi phân tích tự viết vào runs/muse04/J0068/ kèm MANIFEST.json; không PDF, ảnh trang, toàn văn thô hay khóa.

## Tổng số kiểm kê

| Nhóm | Số thư mục | Ghi chú |
|---|---|---|
| Manh Phái | 11 | 8 job sách và 3 đề thực chiến một môn |
| Kỳ Môn | 12 | 10 job sách và 2 đề thực chiến một môn |
| Vedic | 22 | 19 job sách và 3 đề thực chiến một môn |
| Liên môn | 4 | J0052, J0053, J0062, J0063 |
| Khác | 2 | J0073 trading, J0077 soát code, chưa dùng |
| Tổng | 51 | 49 dùng cho gộp lý thuyết, 2 chưa dùng ngoài phạm vi |

- Theo alias: muse01 có 11 thư mục, muse02 có 6, muse03 có 16, muse04 có 9, muse05 có 9; cộng 51.
- Theo loại: 37 job sách Stage A và Stage B, 12 đề thực chiến Tượng pháp, 2 job khác.
- Mọi manifest đọc được đều ghi status done; không thư mục nào trong 51 thư mục thiếu MANIFEST.json tại commit kiểm kê.
- Độ phủ sách không đều: Vedic nhiều nhất vì BPHS và Jataka Parijata chia nhiều phần; Manh Phái ít job hơn nhưng giàu ca thật nhất; Kỳ Môn giàu cấu hình, nghèo ca thật kiểm chứng.
- J0047 là phần INDEX của Jataka Parijata vol2: dùng làm bản đồ tra cứu adhyaya và sloka, không trích quy tắc gốc từ mục lục.
- Các đề thực chiến J0052 tới J0063 là lớp tổng hợp thứ cấp trên job sách; khi gộp, truy ngược về job sách và trang PDF, không coi kết luận thực chiến là nguồn gốc.

## Bảng kiểm kê 51 thư mục runs

| Job | Alias | Môn | Sách hoặc đề | Trạng thái | Dùng hay chưa dùng, lý do |
|---|---|---|---|---|---|
| J0003 | muse01 | Kỳ Môn | Qi Men Dun Jia Destiny Analysis (Joey Yap), 60 trang đầu | done | Dùng: mệnh lý Giáp+cửa, PR/danh |
| J0004 | muse01 | Manh Phái | Uyên Hải Tử Bình, 109 tr | done | Dùng: nền Tử Bình cổ, 24 ca tứ trụ |
| J0017 | muse01 | Vedic | BPHS Santhanam vol1 phần 4/5, PDF292-388 | done | Dùng: arudha, argala, karaka, yogakaraka |
| J0018 | muse01 | Vedic | BPHS Santhanam vol1 phần 5/5, PDF389-482 | done | Dùng: yoga, Raja/Dhana, dasha |
| J0026 | muse01 | Manh Phái | Đoàn thị Lý Tượng học phần 3/3, PDF241-268 | done | Dùng: phụ lục blog, ca nhân vật |
| J0027 | muse01 | Kỳ Môn | Thần Kỳ Chi Môn phần 1/4, PDF1-120 | done | Dùng: nhập môn, khởi cục, cửa/sao/thần |
| J0054 | muse01 | Manh Phái (thực chiến) | Tượng pháp mười thiên can, 40 ca | done | Dùng: biến thể nhật chủ từng can |
| J0060 | muse01 | Vedic (thực chiến) | 12 rashi + 27 nakshatra | done | Dùng: tượng rashi/nakshatra, thiếu ca ghi rõ |
| J0061 | muse01 | Vedic (thực chiến) | 12 bhava + 6 yoga | done | Dùng: bhava karaka, Raja/Dhana/Daridra |
| J0073 | muse01 | Khác | Nghiên cứu trading research_2026-12 | done | Chưa dùng: ngoài ba môn lõi, backtest giao dịch |
| J0077 | muse01 | Khác | Soát code research_2026-12 | done | Chưa dùng: ngoài ba môn lõi, đề xuất vá code |
| J0005 | muse02 | Manh Phái | Manh Phái Nâng Cao Tổng Hợp, 182 tr, 266 ca | done | Dùng: nguồn ca chính, tố công |
| J0010 | muse02 | Kỳ Môn | Qi Men Dun Jia: 28 Constellations (Joey Yap), 254 tr | done | Dùng: tú, lá số mẫu 1955, mệnh lý |
| J0013 | muse02 | Vedic | Phaladeepika (Mantreswara, dịch VSS), 265 tr | done | Dùng: graha/bhava/yoga, cặp vợ chồng thật |
| J0019 | muse02 | Vedic | BPHS Santhanam vol2 phần 1/5, PDF1-111 | done | Dùng: dasha mở đầu vol2 |
| J0028 | muse02 | Kỳ Môn | Thần Kỳ Chi Môn phần 2/4, PDF121-240 | done | Dùng: chiếm sự, dụng thần |
| J0052 | muse02 | Liên môn (thực chiến) | Tượng pháp 12 địa chi, 36 ca | done | Dùng: chi tượng, đối chiếu Kỳ/Vedic |
| J0006 | muse03 | Manh Phái | Manh Phái Lục Thân Cao Cấp, 112 tr | done | Dùng: lục thân, cung-sao, 62 ca |
| J0012 | muse03 | Vedic | Timing Events Through Vimshottari Dasha (K.N. Rao), 97 tr | done | Dùng: ca thật dasha chủ bhava |
| J0016 | muse03 | Vedic | BPHS Santhanam vol1, PDF195-291 | done | Dùng: chủ bhava, upagraha, drishti, Shadbala |
| J0020 | muse03 | Vedic | BPHS Santhanam vol2 phần 2/5, PDF112-222 | done | Dùng: Ch50-58, tổ hợp/dasha |
| J0023 | muse03 | Vedic | BPHS Santhanam vol2, PDF445-553 | done | Dùng: pravrajya, nữ mệnh, remedy, Mangali |
| J0025 | muse03 | Manh Phái | Đoàn thị Lý Tượng học, PDF121-240 | done | Dùng: hợp/mộ/chế, tố công, ca blog |
| J0029 | muse03 | Kỳ Môn | Thần Kỳ Chi Môn phần 3/4, PDF241-360 | done | Dùng: Ch6-11, ca chiếm sự |
| J0032 | muse03 | Kỳ Môn | Kỳ Môn Chỉ Quy, PDF121-240 | done | Dùng: bảng cục, huyền cơ phú, cách cục |
| J0036 | muse03 | Vedic | Brihat Jataka (Iyer), PDF241-292 | done | Dùng: nữ mệnh, drekkana, tính Lagna |
| J0041 | muse03 | Vedic | Jataka Parijata VSS vol1, PDF481-600 | done | Dùng: Rajayoga/nabhasa, Gulika mở đầu |
| J0046 | muse03 | Vedic | Jataka Parijata VSS vol2, PDF361-480 | done | Dùng: Kalacakra-dasa, antardasa |
| J0051 | muse03 | Vedic | Brihat Jataka (Rao), PDF241-274 | done | Dùng: Nashta Jataka, drekkana, tiểu sử |
| J0055 | muse03 | Manh Phái (thực chiến) | Công/hợp/hóa/mộ/chế tượng ra nghề, 32 ca | done | Dùng: cấu hình nghề nghiệp |
| J0057 | muse03 | Kỳ Môn (thực chiến) | Bát môn cửu tinh, 6 cấu hình | done | Dùng: Sinh/Khai/Thương/Tử/Kinh/Bồng |
| J0059 | muse03 | Vedic (thực chiến) | Chín graha Tượng pháp | done | Dùng: graha đảng thế/phản ý tứ |
| J0062 | muse03 | Liên môn (thực chiến) | Nghề/tiền ba môn, 24 mục | done | Dùng: tố công, thời điểm, bhava/dasha |
| J0007 | muse04 | Manh Phái | Manh Phái trung cao cấp giảng nghĩa, 156 tr + BO_SUNG_CA 504 ca | done | Dùng: nguồn ca chính muse04 |
| J0011 | muse04 | Kỳ Môn | Kỳ Môn Độn Giáp Bí Cấp Đại Toàn, 248 tr, 30 quyển | done | Dùng: cách cục, tam kỳ, chiếm sự cổ |
| J0015 | muse04 | Vedic | BPHS Santhanam vol1 phần 2/5, PDF98-194 | done | Dùng: graha/bhava/yoga nền |
| J0022 | muse04 | Vedic | BPHS Santhanam vol2 phần 4/5, PDF334-444 | done | Dùng: Ashtakavarga, Sudarshana, Panchamahapurushas |
| J0031 | muse04 | Kỳ Môn | Kỳ Môn Chỉ Quy phần 1/3, PDF1-120 | done | Dùng: chủ-khách, cát/hung cách, bảng Dương độn |
| J0037 | muse04 | Vedic | Jataka Parijata VSS vol1 phần 1/6, PDF1-120 | done | Dùng: Adh I rasi/varga/bhava, Adh II graha |
| J0042 | muse04 | Vedic | Jataka Parijata VSS vol1 phần 6/6, PDF601-662 | done | Dùng: Gulika, samvatsara, nakshatra/ganda |
| J0047 | muse04 | Vedic | Jataka Parijata VSS vol2 phần 5/6, PDF481-600 (INDEX) | done | Dùng: bản đồ tra cứu adhyaya-sloka, không quy tắc gốc |
| J0053 | muse04 | Liên môn (thực chiến) | Pilot Tượng pháp 8 bản chất, 38 mục ca/cấu hình | done | Dùng: khung chỉ mục tượng J0068 |
| J0008 | muse05 | Manh Phái | Đoàn Kiến Nghiệp 2022 Bắc Kinh cao cấp, 219 tr | done | Dùng: ứng kỳ, tượng pháp, nghề/tài quan/tai họa |
| J0014 | muse05 | Vedic | BPHS Santhanam vol1 phần 1/5, PDF1-97 | done | Dùng: nền graha/rashi/bhava |
| J0021 | muse05 | Vedic | BPHS Santhanam vol2 phần 3/5, PDF223-333 | done | Dùng: antardasa tới prana, Kalachakra đầu |
| J0024 | muse05 | Manh Phái | Đoàn thị Lý Tượng học phần 1/3, PDF1-120 | done | Dùng: âm dương, can chi, phương pháp luận mệnh |
| J0030 | muse05 | Kỳ Môn | Thần Kỳ Chi Môn phần 4/4, PDF361-460 | done | Dùng: phong thủy/thời tiết/đời sống cuối sách |
| J0033 | muse05 | Kỳ Môn | Kỳ Môn Chỉ Quy phần cuối, PDF241-273 | done | Dùng: ca quân sự/chính sự/dân sự cuối sách |
| J0056 | muse05 | Manh Phái (thực chiến) | Thập thần/cung vị/lục thân, 6 cấu hình 24 ca | done | Dùng: biến thể thập thần |
| J0058 | muse05 | Kỳ Môn (thực chiến) | Bát thần, Tam kỳ Lục nghi, chín cung, 39 mục | done | Dùng: thần/kỳ/cung đổi kết quả |
| J0063 | muse05 | Liên môn (thực chiến) | Quan hệ/hôn nhân/cộng sự/người-máy, 27 mục | done | Dùng: Lục Hợp, chủ-khách, bhava 7 |

## Đọc bảng kiểm kê theo môn

### Manh Phái, 11 thư mục

- Sách: J0004 Uyên Hải Tử Bình là nền cổ; J0005, J0007, J0008 là trục Đoàn Kiến Nghiệp; J0006 lục thân; J0024, J0025, J0026 là ba phần Đoàn thị Lý Tượng học.
- Thực chiến: J0054 mười thiên can, J0055 cấu hình nghề, J0056 thập thần và cung vị.
- Mạnh nhất ở ca thật và biến thể cùng cấu hình khác kết quả; yếu ở chuẩn hóa thuật ngữ giữa sách cổ và Manh Phái hiện đại.
- Khi gộp, đảng thế, ý tứ, phản ý tứ, công tượng, hợp tượng, mộ tượng, chế tượng là khung đọc chính; ca hồi tố ghi rõ chưa kiểm chứng độc lập.

### Kỳ Môn, 12 thư mục

- Sách: J0011 Bí Cấp Đại Toàn và J0031, J0032, J0033 Chỉ Quy là trục cổ; J0027, J0028, J0029, J0030 Thần Kỳ Chi Môn đủ bốn phần; J0003 và J0010 là Joey Yap hiện đại.
- Thực chiến: J0057 bát môn cửu tinh, J0058 bát thần, tam kỳ lục nghi, chín cung.
- Mạnh nhất ở hệ vai chủ khách, dụng thần theo câu hỏi, cửa sao thần can và điều kiện cát hung cách; yếu nhất ở ca thật có danh tính, toàn bàn và kết quả.
- Khi gộp, cấu hình sách và cục bảng gắn nhãn riêng, không nâng thành ca thật; J0053 đã ghi Kỳ Môn 0 ca thật trong nguồn chọn lọc của pilot.

### Vedic, 22 thư mục

- Sách: BPHS Santhanam vol1 đủ năm phần qua J0014, J0015, J0016, J0017, J0018; vol2 đủ năm phần qua J0019, J0020, J0021, J0022, J0023.
- Phaladeepika J0013 trọn sách; Rao Vimshottari J0012 trọn sách và giàu ca dasha; Brihat Jataka qua J0036 và J0051 phần cuối hai bản dịch.
- Jataka Parijata qua J0037, J0041, J0042 vol1 và J0046, J0047 vol2; chưa đủ mọi phần của hai tập tại commit kiểm kê, chỗ thiếu ghi là thiếu nguồn đã nộp.
- Thực chiến: J0059 chín graha, J0060 rashi và nakshatra, J0061 bhava và yoga.
- Mạnh ở hệ graha, rashi, bhava, karaka, yoga, dasha và thang thời gian; nhiều quy tắc là công thức sloka, ca thật tập trung ở Rao và vài ca hồi tố người nổi tiếng.

### Liên môn và khác, 6 thư mục

- Liên môn: J0052 mười hai địa chi, J0053 pilot 8 bản chất tượng, J0062 nghề và tiền, J0063 quan hệ, hôn nhân, người máy.
- Bốn đề liên môn dùng để đối chiếu khung và lập CHI_MUC_TUONG.md; quy tắc gốc vẫn truy về job sách từng môn.
- Khác: J0073 nghiên cứu trading và J0077 soát code cùng dữ liệu research_2026-12; chưa dùng vì ngoài ba môn lõi, không chứa quy tắc Manh, Kỳ hay Vedic.
- Hai job khác vẫn nằm trong bảng để kiểm kê đủ 51 thư mục; loại khỏi gộp là quyết định phạm vi, không phải đánh giá chất lượng.

## Cách gộp và giới hạn

- Ba file LY_THUYET_MANH_PHAI.md, LY_THUYET_KY_MON.md, LY_THUYET_CHIEM_TINH.md gom theo chủ đề, mỗi quy tắc giữ job, sách, trang PDF.
- Mâu thuẫn giữa sách cùng môn và giữa các môn đặt cạnh nhau, ghi điều kiện mỗi phía, không tự ý hòa giải khi nguồn chưa đủ.
- Mức chứng cứ tách bốn lớp: ca thật theo sách, cấu hình hoặc cục sách, công thức sloka hoặc quy tắc sách, suy luận biến tượng thời đại.
- Ca thật trong sách là hồi tố do sách kể, chưa kiểm chứng độc lập; ghi như vậy ở mọi chỗ dùng để tránh nâng mức chứng cứ.
- Biến tượng hiện đại và AI là suy luận từ bản chất tượng, gắn nhãn suy luận; không ghi thành điều sách cổ đã nói.
- Nội dung bệnh, chết, hôn nhân, sinh sản, kiện tụng thuật lại trung tính như khẳng định của sách, không khẳng định hiệu lực, không tư vấn y tế hay pháp lý.
- Thuật ngữ đảng thế và ý tứ là của Manh Phái; khi mượn sang Kỳ Môn và Vedic phải dịch thành vai lực tương ứng của môn đó, ghi rõ là mượn khung.
- Trang PDF là trang của file trong muse-inbox theo notes đã nộp; trang in sách chỉ ghi khi notes nguồn đã xác định, tránh lệch số trang giữa các bản.
- Chỗ job nguồn tự ghi chưa chắc OCR, thiếu lớp chữ hoặc thiếu ca được giữ nguyên cảnh báo khi gộp, không làm mất dấu vết bất định.
- J0068 không đọc lại toàn văn mọi sách; gộp từ notes, synthesis, thực chiến đã nộp và truy trang theo các file đó.

## Nhật ký

- Nhận chuỗi J0037, J0042, J0047 trước, J0068 xếp sau khi chuỗi hiện tại xong; không bỏ đề nào.
- J0037, J0042, J0047 đã nộp trong runs/muse04 trước khi gộp J0068 và nằm trong kiểm kê 51 thư mục.
- Kiểm kê bằng script đọc MANIFEST.json và SUMMARY.md của từng thư mục, rồi phân môn thủ công theo môn chính.
- Lập CHI_MUC_TUONG.md từ 8 tượng của J0053, đối chiếu thêm J0052, J0062, J0063 và các đề thực chiến một môn.
- Kiểm tra cuối: đủ 51 dòng bảng, không dòng trích dẫn khối, không khóa, không PDF hay toàn văn thô trong bộ nộp.

## Độ phủ theo bộ sách

- BPHS Santhanam vol1: J0014 PDF1-97, J0015 PDF98-194, J0016 PDF195-291, J0017 PDF292-388, J0018 PDF389-482; đủ năm phần tại commit kiểm kê.
- BPHS Santhanam vol2: J0019 PDF1-111, J0020 PDF112-222, J0021 PDF223-333, J0022 PDF334-444, J0023 PDF445-553; đủ năm phần.
- Jataka Parijata VSS vol1: J0037 PDF1-120, J0041 PDF481-600, J0042 PDF601-662 đã nộp; khoảng giữa chưa có trong 51 thư mục, không suy ra nội dung phần thiếu.
- Jataka Parijata VSS vol2: J0046 PDF361-480 và J0047 PDF481-600 phần INDEX đã nộp; phần đầu tập chưa có trong kiểm kê này.
- Thần Kỳ Chi Môn: J0027, J0028, J0029, J0030 đủ bốn phần PDF1-460 theo thứ tự.
- Kỳ Môn Chỉ Quy: J0031 PDF1-120, J0032 PDF121-240, J0033 PDF241-273; đủ ba phần theo phạm vi các job đã nộp.
- Đoàn thị Lý Tượng học: J0024 PDF1-120, J0025 PDF121-240, J0026 PDF241-268; đủ ba phần.
- Manh Phái trục Đoàn Kiến Nghiệp: J0005 nâng cao tổng hợp, J0007 trung cao cấp giảng nghĩa kèm bổ sung ca, J0008 Bắc Kinh cao cấp 2022; ba sách chồng chủ đề, ca trùng phải khử trùng khi gộp.
- Sách trọn một job: J0004, J0005, J0006, J0007, J0008, J0010, J0011, J0012, J0013; các job còn lại là phần của sách nhiều tập.
- Joey Yap: J0003 chỉ 60 trang đầu Destiny Analysis, J0010 trọn 28 Constellations; hai sách khác hệ trình bày, không trộn quy tắc mệnh lý và chiếm sự.
- Brihat Jataka: J0036 bản Iyer và J0051 bản Rao đều phần cuối; dùng đối chiếu dịch giả, không coi là độ phủ toàn sách.
- Phaladeepika J0013 và BPHS cùng truyền thống Parashari nhưng khác tác giả, khác ngưỡng và công thức ở nhiều chỗ; mâu thuẫn giữ cạnh nhau.

## Mức chứng cứ dùng khi gộp

- Lớp 1, ca thật theo sách: có dữ liệu lá số hoặc tứ trụ và kết quả sách kể; mạnh nhất ở Manh Phái và Rao Vedic, vẫn là hồi tố chưa kiểm chứng độc lập.
- Lớp 2, cấu hình hoặc cục sách: tổ hợp cửa sao thần can, cách cục, lá số mẫu; mạnh ở Kỳ Môn, cho điều kiện đọc chứ không cho tần suất kết quả.
- Lớp 3, công thức sloka hoặc quy tắc sách: graha ở bhava, yoga, dasha chủ nhà, thập thần, cửa theo đề; cần điều kiện phẩm giá, đảng thế, vận để áp.
- Lớp 4, suy luận biến tượng: nghề số, nền tảng, AI, người máy; chỉ mở rộng bản chất tượng, gắn nhãn suy luận và nêu điều kiện sai.
- Cùng một quy tắc có thể có nhiều lớp chứng cứ ở các job khác nhau; ghi lớp cao nhất kèm lớp còn lại, không cộng dồn thành chắc chắn.
- Ca trùng giữa J0005, J0007, J0008 hoặc giữa đề thực chiến và job sách chỉ tính một ca khi đếm biến thể.
- Lá số người nổi tiếng hồi tố trong BPHS và Phaladeepika tách khỏi ca Rao có mốc thời gian dasha rõ.
- Cục bảng Kỳ Môn trong J0031 và J0032 là dữ liệu bàn tra sẵn; chưa ghép câu hỏi và kết quả thì không tính là ca.

## Điểm cần giữ khi đọc ba file lý thuyết

- Manh Phái neo vào nhật chủ và đảng thế của tứ trụ, vận là thang thời gian chính.
- Kỳ Môn neo vào dụng thần theo câu hỏi và vai chủ khách, thời điểm cục là thang thời gian chính.
- Vedic neo vào Lagna, Chandra và karaka, dasha là thang thời gian chính.
- Ba điểm neo khác nhau nên cùng một bản chất tượng cho ba loại câu trả lời: đời người, việc trước mắt, giai đoạn đời.
- Chỉ mục tượng nối ba môn ở tầng bản chất và câu hỏi, không đồng nhất ký hiệu: dịch mã không bằng Shani lang thang, Khai môn không bằng nhà 10.
- Chỗ một môn thiếu ký hiệu tương đương ghi thiếu, như Vedic thiếu dịch mã riêng và Kỳ Môn thiếu đề hôn nhân chi tiết trong nguồn pilot.
- Ngưỡng số học Vedic như rekha, Shadbala, phẩm giá rasi không dịch sang điểm số Manh hay Kỳ; giữ thang riêng từng môn.
- Thuật ngữ cát hung trong sách cổ thuật lại theo sách; khi áp cho người đang sống phải qua bối cảnh, nghề, nơi ở, giới tính, thời đại và kiểm chứng.
- Bảng kiểm kê là danh sách chốt tại commit nêu ở preflight; job nộp sau đó cần kiểm kê bổ sung, không tự thêm vào số 51.
- Tên sách trong bảng rút gọn để đọc bảng; tên đầy đủ, tác giả, dịch giả và SHA-256 nằm trong MANIFEST.json của từng job nguồn.
- File này là nhật ký và kiểm kê của J0068; nội dung lý thuyết nằm ở ba file LY_THUYET và chỉ mục tượng, không lặp quy tắc tại đây.
