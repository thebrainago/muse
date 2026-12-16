# BANG_BANG_CHUNG — Bằng chứng phép định cung mệnh Kỳ Môn (cổng G3)

Gom từ 12 job đầu vào: J0079, J0080, J0081, J0105, J0106, J0110, J0114, J0115, J0116, J0119, J0120, J0133. J0134 (muse03) chưa có trong repo tại thời điểm làm J0139 nên không có dòng nào từ J0134. Bản máy đọc là `BANG_BANG_CHUNG.csv` cùng nội dung.

91 dòng: `can_nam` 35, `can_ngay` 10, `khong_noi` 46. Phân loại: `truc_tiep` 62, `suy_ra` 11, trống 18 (nguồn chưa đọc được phụ đề/chưa tiếp cận, không phân loại). Độ tin nguồn: `co_thu` 53 dòng, `bai_giang` 28, `sach_hien_dai` 6, `ca_that` 4.

Đọc bảng phải khử trùng lặp: cùng một sách/đoạn được nhiều job ghi lại (Thống Tông quyển 12, Nguyên Linh Kinh, Diễn Nghĩa quyển 1, Yên Ba, Bảo Giám, Joey Yap 2013, bốn nguồn web trùng giữa J0116 và J0133), nên 91 dòng không phải 91 nguồn độc lập. Điểm cốt lõi sau khử trùng lặp: cổ thư trực tiếp ủng hộ can năm có 22 dòng và không dòng cổ thư nào ủng hộ can ngày; cả 10 dòng can ngày đều là sách/bài giảng hiện đại, phần lớn thuộc hệ Joey Yap và các hệ lai nhật chủ. Bốn dòng ca thật ghi `khong_noi` vì cả hai phép đều dưới tỷ lệ nền ở cả hai job, thứ hạng đảo nhau (xem `CA_THAT_G3.md`).

| Job | Nguồn | Câu then chốt (≤ 20 từ) | Ủng hộ | Phân loại | Độ tin nguồn | File nguồn |
|---|---|---|---|---|---|---|
| J0079 | Yên Ba Điếu Tẩu Ca (Wikisource) | Không có mục mệnh cung hay bản mệnh trong ca quyết | khong_noi | truc_tiep | co_thu | `runs/muse01/J0079/notes/01_yen_ba_dieu_tau_ca.md` |
| J0079 | Độn Giáp Diễn Nghĩa quyển 1 QT83 | Hợp bản mệnh hành niên sinh vượng mới toàn mỹ | can_nam | suy_ra | co_thu | `runs/muse01/J0079/notes/02_don_giap_dien_nghia_quyen1.md` |
| J0079 | Độn Giáp Diễn Nghĩa quyển 1 QT55 niên gia | Niên gia trực phù theo niên can trực sử niên chi | khong_noi | truc_tiep | co_thu | `runs/muse01/J0079/notes/02_don_giap_dien_nghia_quyen1.md` |
| J0079 | Độn Giáp Diễn Nghĩa quyển 2 QT108 Canh cách | Canh gia niên can tuế cách gia nhật can nhật cách | khong_noi | truc_tiep | co_thu | `runs/muse01/J0079/notes/03_don_giap_dien_nghia_quyen2.md` |
| J0080 | Độn Giáp Diễn Nghĩa quyển 3 | Không có đoạn niên mệnh hay cung mệnh trong quyển 3 | khong_noi | truc_tiep | co_thu | `runs/muse03/J0080/notes/01_don_giap_dien_nghia_q3.md` |
| J0080 | Độn Giáp Diễn Nghĩa quyển 4 | Không có đoạn niên mệnh hay cung mệnh trong quyển 4 | khong_noi | truc_tiep | co_thu | `runs/muse03/J0080/notes/02_don_giap_dien_nghia_q4.md` |
| J0080 | Nguyên Linh Kinh bệnh thọ | Niên can đắc Sinh môn bất tử Tử môn nan dũ | can_nam | truc_tiep | co_thu | `runs/muse03/J0080/notes/03_nguyen_linh_kinh_1.md` |
| J0080 | Nguyên Linh Kinh quan lộ | Lịch nhậm quy kết niên can địa bàn | can_nam | truc_tiep | co_thu | `runs/muse03/J0080/notes/03_nguyen_linh_kinh_1.md` |
| J0080 | Nguyên Linh Kinh công danh khoa cử | Nhật can là sĩ tử không gọi là mệnh | khong_noi | truc_tiep | co_thu | `runs/muse03/J0080/notes/03_nguyen_linh_kinh_1.md` |
| J0080 | Nguyên Linh Kinh hình ngục | Niên mệnh cùng xét với nhật can hai vai khác nhau | can_nam | truc_tiep | co_thu | `runs/muse03/J0080/notes/04_nguyen_linh_kinh_2.md` |
| J0080 | Nguyên Linh Kinh hành nhân viễn tín | Hành nhân niên mệnh hợp can chi cục | can_nam | truc_tiep | co_thu | `runs/muse03/J0080/notes/04_nguyen_linh_kinh_2.md` |
| J0080 | Nguyên Linh Kinh hành nhân tín | Tam kỳ cát môn gia niên can tức đáo | can_nam | truc_tiep | co_thu | `runs/muse03/J0080/notes/04_nguyen_linh_kinh_2.md` |
| J0081 | Thống Tông quyển 12 QT116 | Niên mệnh lấy niên can vào sinh thời cục làm mệnh | can_nam | truc_tiep | co_thu | `runs/muse05/J0081/notes/03_thong_tong_huyen_co_phu.md` |
| J0081 | Thống Tông quyển 12 chính thời QT116 | Chính thời lấy Trực Phù cung làm bản thân | khong_noi | truc_tiep | co_thu | `runs/muse05/J0081/notes/03_thong_tong_huyen_co_phu.md` |
| J0081 | Thống Tông quyển 12 QT117 lục thân | Lục thân theo sinh khắc với can mệnh | can_nam | truc_tiep | co_thu | `runs/muse05/J0081/notes/03_thong_tong_huyen_co_phu.md` |
| J0081 | Thống Tông quyển 12 QT118 bát tướng | Bát tướng lâm bản mệnh quyết tính tình họa phúc | can_nam | truc_tiep | co_thu | `runs/muse05/J0081/notes/03_thong_tong_huyen_co_phu.md` |
| J0081 | Thống Tông quyển 12 QT119 mệnh cung cách cục | Tam độn tại mệnh cung chỉ an thủ gia viên | can_nam | truc_tiep | co_thu | `runs/muse05/J0081/notes/03_thong_tong_huyen_co_phu.md` |
| J0081 | Thống Tông quyển 12 QT120 trạch nhật | Trạch nhật tránh bản mệnh hành niên hình xung | can_nam | suy_ra | co_thu | `runs/muse05/J0081/notes/03_thong_tong_huyen_co_phu.md` |
| J0081 | Thống Tông quyển 3 QT66 tứ thần | Kỵ để tứ thần lâm niên mệnh tướng quân | can_nam | suy_ra | co_thu | `runs/muse05/J0081/notes/02_thong_tong_quyen3.md` |
| J0081 | Thống Tông quyển 1 phàm lệ chọn trạch QT8 | Dương trạch phối mệnh chủ âm trạch hóa mệnh sơn | khong_noi | truc_tiep | co_thu | `runs/muse05/J0081/notes/01_thong_tong_quyen1_2.md` |
| J0081 | Thống Tông quyển 1-2 QT21 Canh cách | Canh lâm tuế can tuế cách lâm nhật can nhật cách | khong_noi | truc_tiep | co_thu | `runs/muse05/J0081/notes/01_thong_tong_quyen1_2.md` |
| J0081 | Bảo Giám phàm lệ chọn trạch QT128 | Dương trạch phối sinh mệnh chủ âm trạch hóa mệnh sơn | khong_noi | truc_tiep | co_thu | `runs/muse05/J0081/notes/04_bao_giam_thich_nghia_44.md` |
| J0081 | Bảo Giám Yên Ba ca chú Tuế Cách ví dụ | Canh lâm niên can Tân ở Cấn thành tuế cách | khong_noi | truc_tiep | co_thu | `runs/muse05/J0081/notes/05_bao_giam_yen_ba_ca.md` |
| J0081 | Bảo Giám Yên Ba Điếu Tẩu ca | Không có đoạn định nghĩa cung mệnh một đời | khong_noi | suy_ra | co_thu | `runs/muse05/J0081/notes/05_bao_giam_yen_ba_ca.md` |
| J0105 | 奇門遁甲統宗 (Thống Tông) Wikisource | 推人年命，以局内年干为主 | can_nam | truc_tiep | co_thu | `runs/muse01/J0105/DOAN_BANG_CHUNG.md` |
| J0105 | 遁甲演義 quyển 1 (Diễn Nghĩa q1) | niên mệnh thừa cát tinh; sinh mệnh theo cục thuận nghịch | can_nam | truc_tiep | co_thu | `runs/muse01/J0105/DOAN_BANG_CHUNG.md` |
| J0105 | 奇門遁甲元靈經 (Nguyên Linh Kinh) | bản mệnh niên can lạc cung Sinh môn không chết | can_nam | truc_tiep | co_thu | `runs/muse01/J0105/DOAN_BANG_CHUNG.md` |
| J0105 | 奇門寶鑑御定 (Bảo Giám) | chỉ sinh mệnh phối môn kỳ trong chọn trạch | khong_noi | truc_tiep | co_thu | `runs/muse01/J0105/DOAN_BANG_CHUNG.md` |
| J0105 | 煙波釣叟歌 (Yên Ba Điếu Tẩu Ca) | không 年命/本命/命宮 trong toàn ca | khong_noi | truc_tiep | co_thu | `runs/muse01/J0105/DOAN_BANG_CHUNG.md` |
| J0105 | Qi Men Dun Jia Destiny Analysis (Joey Yap 2013) qua J0003 | can ngày Life Stem thiên bàn là Destiny Palace | can_ngay | truc_tiep | sach_hien_dai | `runs/muse01/J0105/DOAN_BANG_CHUNG.md` |
| J0106 | ca thật 22 người rất nổi tiếng, nhánh A can năm, 88 nhận định | A 45/88 = 51,1% dưới nền 63,6%, không vượt nền | khong_noi | truc_tiep | ca_that | `runs/muse01/J0106/TY_LE.md` |
| J0106 | ca thật 22 người rất nổi tiếng, nhánh B can ngày, 88 nhận định | B 40/88 = 45,5% dưới nền 63,6%, không vượt nền | khong_noi | truc_tiep | ca_that | `runs/muse01/J0106/TY_LE.md` |
| J0110 | 武備志 archive.org set 02092301-63.cn quyển 43-105 | chưa tiếp cận phần Độn Giáp quyển 145-240 | khong_noi |  | co_thu | `runs/muse03/J0110/WUBEIZHI.md` |
| J0110 | 奇門遁甲元靈經 (Nguyên Linh Kinh) dòng 848/870/888/926/942/1013 | thiên bàn niên mệnh lạc cung trong/ngoài định về quê | can_nam | truc_tiep | co_thu | `runs/muse03/J0110/WUBEIZHI.md` |
| J0110 | 遁甲演義 quyển 3-4 bản raw | không thấy 年命/本命 trong quyển 3-4 | khong_noi | truc_tiep | co_thu | `runs/muse03/J0110/BANG_BANG_CHUNG.md` |
| J0110 | Joey Yap Destiny Analysis qua J0003 notes/03 | can ngày life stem là cung mệnh | can_ngay | truc_tiep | sach_hien_dai | `runs/muse03/J0110/NGUON.csv` |
| J0110 | xianshengzhe.com/qmdj21.html niên mệnh đoạn sự | niên mệnh theo can năm | can_nam | truc_tiep | sach_hien_dai | `runs/muse03/J0110/NGUON.csv` |
| J0110 | YouTube Y01 Animated QMDJ Chapter 003 Palaces https://www.youtube.com/watch?v=bpQBfcSBKgA | phụ đề chưa lấy được; chỉ có metadata | khong_noi |  | bai_giang | `runs/muse03/J0110/YOUTUBE.md` |
| J0110 | YouTube Y02 QiMen Art of Strategic Execution Joey Yap https://www.youtube.com/shorts/uYiORhvvywo | phụ đề chưa lấy được; chỉ có metadata | khong_noi |  | bai_giang | `runs/muse03/J0110/YOUTUBE.md` |
| J0110 | YouTube Y03 Qi MEN DESTINY https://www.youtube.com/shorts/FRx3wFu3xJg | phụ đề chưa lấy được; chỉ có metadata | khong_noi |  | bai_giang | `runs/muse03/J0110/YOUTUBE.md` |
| J0110 | YouTube Y04 Ky Mon Hui Lee EP54 https://www.youtube.com/watch?v=cEfMMJRxbM4 | phụ đề chưa lấy được; chỉ có metadata | khong_noi |  | bai_giang | `runs/muse03/J0110/YOUTUBE.md` |
| J0110 | YouTube Y05 Logic Phong Thuy Ky Mon Bat Tu https://www.youtube.com/watch?v=pSX_AnZtysc | phụ đề chưa lấy được; chỉ có metadata | khong_noi |  | bai_giang | `runs/muse03/J0110/YOUTUBE.md` |
| J0110 | YouTube Y06 Ultimate QMDJ App https://www.youtube.com/shorts/tUYf2nh8pMU | phụ đề chưa lấy được; chỉ có metadata | khong_noi |  | bai_giang | `runs/muse03/J0110/YOUTUBE.md` |
| J0110 | YouTube Y07 2027 su nghiep Ky Mon https://www.youtube.com/watch?v=O7hkXqypySs | phụ đề chưa lấy được; chỉ có metadata | khong_noi |  | bai_giang | `runs/muse03/J0110/YOUTUBE.md` |
| J0110 | YouTube Y08 RenerQi Sep 2025 forecast https://www.youtube.com/live/wIZH9LXjIzM | phụ đề chưa lấy được; chỉ có metadata | khong_noi |  | bai_giang | `runs/muse03/J0110/YOUTUBE.md` |
| J0114 | Thống Tông quyển 12 định nghĩa niên mệnh | Lấy can năm làm mệnh trên cục giờ sinh | can_nam | truc_tiep | co_thu | `runs/muse05/J0114/CUNG_MENH_CO_THU.md` |
| J0114 | Thống Tông quyển 12 chính thời | Không biết bản mệnh thì chiếm chính thời Trực Phù | khong_noi | truc_tiep | co_thu | `runs/muse05/J0114/CUNG_MENH_CO_THU.md` |
| J0114 | Thống Tông quyển 12 lục thân môn thần cách | Đọc lục thân bát môn bát tướng tại cung bản mệnh | can_nam | truc_tiep | co_thu | `runs/muse05/J0114/CUNG_MENH_CO_THU.md` |
| J0114 | Thống Tông quyển 12 trạch nhật hành niên | Bản mệnh hành niên nên tránh hình xung phá hại | can_nam | suy_ra | co_thu | `runs/muse05/J0114/CUNG_MENH_CO_THU.md` |
| J0114 | Thống Tông quyển 3 tứ thần | Tránh tứ thần lâm niên mệnh của tướng | can_nam | suy_ra | co_thu | `runs/muse05/J0114/CUNG_MENH_CO_THU.md` |
| J0114 | Độn Giáp Diễn Nghĩa quyển 1 bản mệnh hành niên | Niên mệnh thừa cát tinh kỳ môn sinh vượng | can_nam | suy_ra | co_thu | `runs/muse05/J0114/CUNG_MENH_CO_THU.md` |
| J0114 | Yên Ba Điếu Tẩu Ca toàn văn đã rà | Không thấy đoạn niên mệnh bản mệnh hành niên | khong_noi | truc_tiep | co_thu | `runs/muse05/J0114/CUNG_MENH_CO_THU.md` |
| J0114 | Bảo Giám phàm lệ chọn trạch | Sinh mệnh hóa mệnh phối môn kỳ chọn đất nhà | khong_noi | truc_tiep | co_thu | `runs/muse05/J0114/CUNG_MENH_CO_THU.md` |
| J0114 | Bảo Giám tuế cách | Canh gia lên can năm là tuế cách hung | khong_noi | truc_tiep | co_thu | `runs/muse05/J0114/CUNG_MENH_CO_THU.md` |
| J0114 | Nguyên Linh Kinh qua notes J0080 | Bệnh khoa danh hình ngục hành nhân neo can năm | can_nam | suy_ra | co_thu | `runs/muse05/J0114/CUNG_MENH_CO_THU.md` |
| J0114 | Joey Yap 2013 qua J0105 và J0003 | Can ngày thiên bàn là cung mệnh môn mệnh | can_ngay | truc_tiep | sach_hien_dai | `runs/muse05/J0114/CUNG_MENH_CO_THU.md` |
| J0115 | 武備志 Kỳ Môn Huyền Lãm/Cảnh Hựu quyển 177-181 | không đoạn nào định cung mệnh luận một đời | khong_noi | truc_tiep | co_thu | `runs/muse01/J0115/DOAN_BANG_CHUNG.md` |
| J0115 | 武備志 chiếm phong/Lục Nhâm quyển 166 và 184 | bản mệnh là chi thái tuế năm sinh; hành niên riêng | can_nam | truc_tiep | co_thu | `runs/muse01/J0115/DOAN_BANG_CHUNG.md` |
| J0115 | 奇門遁甲祕笈大全 (Bí Cấp Đại Toàn) quyển 10 ctext | niên mệnh tọa hợp kỳ môn; nhật can là vai việc | can_nam | truc_tiep | co_thu | `runs/muse01/J0115/DOAN_BANG_CHUNG.md` |
| J0115 | 遁甲指歸 (Chỉ Quy) quyển 34 Võ Hầu Huyền Cơ Phú | người lấy can năm làm mệnh; cục giờ sinh làm định | can_nam | truc_tiep | co_thu | `runs/muse01/J0115/DOAN_BANG_CHUNG.md` |
| J0115 | 奇門遁甲統宗 qua J0105 | can năm là bản mệnh/niên mệnh | can_nam | truc_tiep | co_thu | `runs/muse01/J0115/BANG_BANG_CHUNG.md` |
| J0115 | 奇門遁甲元靈經 qua J0105 | bản mệnh niên can lạc cung | can_nam | truc_tiep | co_thu | `runs/muse01/J0115/BANG_BANG_CHUNG.md` |
| J0115 | 遁甲演義 qua J0105 | bản mệnh và hành niên theo năm sinh | can_nam | truc_tiep | co_thu | `runs/muse01/J0115/BANG_BANG_CHUNG.md` |
| J0116 | Y01 Animated QMDJ Palaces (video YouTube) | không lấy được phụ đề, chưa phân loại được | khong_noi |  | bai_giang | `runs/muse01/J0116/VIDEO.csv` |
| J0116 | Y02 Joey Yap Strategic Execution (video YouTube) | không lấy được phụ đề, chưa phân loại được | khong_noi |  | bai_giang | `runs/muse01/J0116/VIDEO.csv` |
| J0116 | Y03 Qi MEN DESTINY (video YouTube) | không lấy được phụ đề, chưa phân loại được | khong_noi |  | bai_giang | `runs/muse01/J0116/VIDEO.csv` |
| J0116 | Y04 Ky Mon Hui Lee EP54 (video YouTube) | không lấy được phụ đề, chưa phân loại được | khong_noi |  | bai_giang | `runs/muse01/J0116/VIDEO.csv` |
| J0116 | Y05 Logic Phong Thuy Ky Mon Bat Tu (video YouTube) | không lấy được phụ đề, chưa phân loại được | khong_noi |  | bai_giang | `runs/muse01/J0116/VIDEO.csv` |
| J0116 | Y06 Ultimate QMDJ App (video YouTube) | không lấy được phụ đề, chưa phân loại được | khong_noi |  | bai_giang | `runs/muse01/J0116/VIDEO.csv` |
| J0116 | Y07 2027 su nghiep Ky Mon (video YouTube) | không lấy được phụ đề, chưa phân loại được | khong_noi |  | bai_giang | `runs/muse01/J0116/VIDEO.csv` |
| J0116 | Y08 RenerQi forecast (video YouTube) | không lấy được phụ đề, chưa phân loại được | khong_noi |  | bai_giang | `runs/muse01/J0116/VIDEO.csv` |
| J0116 | W01 Thiểm Tây Thịnh Triết niên mệnh đoạn sự (web) | niên mệnh là can năm sinh, nhật can trạng thái hiện tại | can_nam | truc_tiep | bai_giang | `runs/muse01/J0116/PHU_DE_GHI_CHU.md` |
| J0116 | W02 MJC mệnh bàn (web) | nhật can mệnh chủ, niên mệnh là chi năm sinh | can_ngay | truc_tiep | bai_giang | `runs/muse01/J0116/PHU_DE_GHI_CHU.md` |
| J0116 | W03 Joey Yap sách J0003 | Life Stem can ngày thiên bàn, Destiny Palace | can_ngay | truc_tiep | sach_hien_dai | `runs/muse01/J0116/PHU_DE_GHI_CHU.md` |
| J0116 | W04 Luận Giải Tử Vi bàn hỏi việc (web) | can ngày người hỏi, không dạy cung mệnh luận đời | khong_noi | truc_tiep | bai_giang | `runs/muse01/J0116/PHU_DE_GHI_CHU.md` |
| J0119 | ca thật 24 người ít nổi tiếng hơn, nhánh A can năm, 120 nhận định | A 65/120 = 54,2% dưới nền 80%, p = 0,691 | khong_noi | truc_tiep | ca_that | `runs/muse03/J0119/TY_LE.md` |
| J0119 | ca thật 24 người ít nổi tiếng hơn, nhánh B can ngày, 120 nhận định | B 74/120 = 61,7% dưới nền 80%, p = 0,102 | khong_noi | truc_tiep | ca_that | `runs/muse03/J0119/TY_LE.md` |
| J0120 | 奇門遁甲元靈經 dòng 942 | thiên bàn niên mệnh lạc cung trong/ngoài | can_nam | truc_tiep | co_thu | `runs/muse03/J0120/CHI_TIET_2_THIEN_DIA_BAN.md` |
| J0120 | 遁甲演義 quyển 3 dòng 158/161/171 | bố ngũ cung tắc ký Khôn thổ; phi chính vị | khong_noi | truc_tiep | co_thu | `runs/muse03/J0120/CHI_TIET_3_KY_TRUNG_CUNG.md` |
| J0120 | 遁甲演義 quyển 3 lục nghi tuần giờ, J0120 suy ra cho mệnh | năm Giáp lấy nghi tuần năm, ví dụ Giáp Tý thành Mậu | can_nam | suy_ra | co_thu | `runs/muse03/J0120/CHI_TIET_1_GIAP.md` |
| J0120 | 遁甲演義 quyển 3 tiết khí và tứ trụ, J0120 suy ra mốc năm | đổi can năm theo Lập Xuân nhất quán khí học | can_nam | suy_ra | co_thu | `runs/muse03/J0120/CHI_TIET_4_MOC_DOI_NAM.md` |
| J0133 | W01 Thịnh Triết niên mệnh (web) | niên mệnh can năm sinh, nhật can hiện tại | can_nam | truc_tiep | bai_giang | `runs/muse01/J0133/PHU_DE_GHI_CHU.md` |
| J0133 | W02 Mã Học Thanh ghi chép lớp cao cấp | trắc vận khí chủ yếu niên mệnh theo can năm sinh | can_nam | truc_tiep | bai_giang | `runs/muse01/J0133/PHU_DE_GHI_CHU.md` |
| J0133 | W03 MJC mệnh bàn (web) | nhật can mệnh chủ, niên mệnh chi năm | can_ngay | truc_tiep | bai_giang | `runs/muse01/J0133/PHU_DE_GHI_CHU.md` |
| J0133 | W04 Joey Yap sách J0003 | Life Stem can ngày thiên bàn Destiny Palace | can_ngay | truc_tiep | sach_hien_dai | `runs/muse01/J0133/PHU_DE_GHI_CHU.md` |
| J0133 | W05 RenerQi Qi Men Destiny (web) | Destiny tầng Joey Yap tạo mới, Life Stem can ngày | can_ngay | truc_tiep | bai_giang | `runs/muse01/J0133/PHU_DE_GHI_CHU.md` |
| J0133 | W06 Joey Yap Academy mô tả khóa | Destiny Palace và Life Stem hệ Joey Yap | can_ngay | suy_ra | bai_giang | `runs/muse01/J0133/PHU_DE_GHI_CHU.md` |
| J0133 | W07 Luận Giải Tử Vi bàn hỏi việc (web) | can ngày người hỏi bàn việc, không cung mệnh đời | khong_noi | truc_tiep | bai_giang | `runs/muse01/J0133/PHU_DE_GHI_CHU.md` |
| J0133 | W08 Tử Kỳ Cửu Cung luận mệnh mô tả khóa | cung can ngày là bản thân | can_ngay | truc_tiep | bai_giang | `runs/muse01/J0133/PHU_DE_GHI_CHU.md` |
| J0133 | W09 Bilibili khóa Kỳ Môn metadata | chỉ metadata, chưa rõ phép, không CC trích được | khong_noi |  | bai_giang | `runs/muse01/J0133/PHU_DE_GHI_CHU.md` |
| J0133 | W10 qimen.pro Kỳ Môn luận sự (web) | Bát Tự luận mệnh, Kỳ Môn luận sự giờ hỏi | khong_noi | truc_tiep | bai_giang | `runs/muse01/J0133/PHU_DE_GHI_CHU.md` |

Quy ước: `ung_ho` là phép nguồn đó dạy/ủng hộ cho cung mệnh luận một đời; nhật can vai người hỏi/việc chiếm ghi `khong_noi`. Nguồn chưa lấy được phụ đề ghi `khong_noi` và để trống phân loại — đó là khoảng trống chưa đọc, không phải bằng chứng nguồn im lặng.
