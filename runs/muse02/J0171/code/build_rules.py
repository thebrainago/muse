# -*- coding: utf-8 -*-
"""build_rules.py — Sinh rules.json và BANG_TU_HOA.csv, kiểm schema, thống kê.

Mỗi luật gồm: id, nhom, ten, phat_bieu, dieu_kien, ket_luan, linh_vuc,
dieu_kien_pha, nguon, do_tin_cay_nguon, kiem_dinh_duoc_bang_code, ma_gia_code.
dieu_kien có trường "loai" để apply_rules_demo.py kiểm tra bằng code khi
kiem_dinh_duoc_bang_code = true.
"""
import csv
import json
from collections import Counter
from pathlib import Path

from tuvi_core import TU_HOA, TU_HOA_BIEN_THE, CAN, HOA_TEN

BASE = Path(__file__).resolve().parent.parent

NGUON_TOAN_THU = "Tử Vi Đẩu Số Toàn Thư (《紫微斗數全書》)"
NGUON_THAI_VI = "Thái Vi Phú (《太微賦》, Toàn Thư quyển một)"
NGUON_COT_TUY = "Cốt Tủy Phú (《骨髓賦》, Toàn Thư quyển một)"
NGUON_DIEN_GIAI = "diễn giải kiến thức chung"

RULES = []


def R(nhom, ten, phat_bieu, dieu_kien, ket_luan, linh_vuc, pha, nguon,
      tin_cay, code_duoc, ma_gia):
    RULES.append({
        "nhom": nhom, "ten": ten, "phat_bieu": phat_bieu, "dieu_kien": dieu_kien,
        "ket_luan": ket_luan, "linh_vuc": linh_vuc, "dieu_kien_pha": pha,
        "nguon": nguon, "do_tin_cay_nguon": tin_cay,
        "kiem_dinh_duoc_bang_code": code_duoc, "ma_gia_code": ma_gia,
    })


# ===================== NHÓM chinh_tinh (22 luật) =====================
# 14 chính tinh thủ Mệnh — điều kiện kiểm được bằng code: sao tại cung Mệnh.
_THU_MENH = [
    ("Tử Vi thủ Mệnh", "Tử Vi", "sự nghiệp",
     "Tử Vi (紫微), đế tinh thuộc Thổ, dương, thủ cung Mệnh: người có khí chất lãnh đạo, trọng danh dự, thích nắm quyền chủ động; cần Tả Phù, Hữu Bật, Văn Xương, Văn Khúc, Thiên Khôi, Thiên Việt hội chiếu mới thành cách quý hiển, thiếu phụ tá thì cô độc, 'đế tinh không người phò'.",
     "Có tố chất lãnh đạo và danh vị; thành tựu lớn khi tam phương tứ chính có cát tinh phò tá.",
     "Mệnh gặp Không Kiếp, Kình Đà, Hỏa Linh đồng cung/xung chiếu; Tử Vi hãm địa (Mão, Dậu) lại không có cát tinh hội chiếu thì giảm quý, dễ cô độc, tự phụ.",
     "Toàn Thư, 《諸星問答論》 '問紫微所主若何' và 《太微賦》: '紫微天府全依輔弼之功' (Tử Vi Thiên Phủ toàn nhờ công phụ bật).", "da_doi_chieu"),
    ("Thiên Cơ thủ Mệnh", "Thiên Cơ", "tính cách",
     "Thiên Cơ (天機), thuộc Mộc, âm, thủ Mệnh: thông minh, mưu trí, linh hoạt, giỏi tính toán và thích ứng; đời nhiều biến động, hay thay đổi nghề nghiệp, chỗ ở.",
     "Trí tuệ và khả năng ứng biến tốt; hợp công việc cần mưu lược, kỹ thuật, di chuyển.",
     "Thiên Cơ hãm địa gặp sát tinh, Hóa Kỵ: đa mưu nhưng bất an, lo xa, dễ suy nhược thần kinh; gặp Cự Môn hãm thì thị phi.",
     "Toàn Thư, 《諸星問答論》 '問天機所主如何'; 《形性賦》: '天機為不長不短之姿，情懷好善'.", "da_doi_chieu"),
    ("Thái Dương thủ Mệnh", "Thái Dương", "sự nghiệp",
     "Thái Dương (太陽), thuộc Hỏa, dương, chủ quý (danh vị): thủ Mệnh đắc địa (Dần đến Ngọ, sáng nhất tại Ngọ 'Nhật lệ trung thiên') thì quang minh, nhiệt tình, có danh vị; hãm địa (Tuất đến Sửu) thì lao tâm, bỏ sức nhiều mà danh ít.",
     "Đắc địa: quý hiển, danh tiếng, hợp vị trí lãnh đạo, công chúng. Hãm địa: vất vả vì người, cần cát tinh cứu giải.",
     "Thái Dương hãm địa gặp Hóa Kỵ, sát tinh: tổn danh, mệt mỏi, quan hệ với cha/chồng trắc trở; 'Nhật Nguyệt phản bối' là điều cổ thư kiêng nhất.",
     "《太微賦》: '太陽居午，謂之日麗中天，有專權之貴' và '日月最嫌反背'.", "da_doi_chieu"),
    ("Vũ Khúc thủ Mệnh", "Vũ Khúc", "tài lộc",
     "Vũ Khúc (武曲), tài tinh thuộc Kim, âm, thủ Mệnh: cương quyết, thực tế, giỏi quản lý tiền tài và hành động; đắc địa (Thìn Tuất Sửu Mùi, Tý Ngọ) thì giàu có, uy quyền tài chính.",
     "Khả năng kiếm tiền và quản trị tài chính mạnh; hợp tài chính, kinh doanh, kỹ thuật.",
     "Vũ Khúc hãm địa gặp sát tinh, Hóa Kỵ: cô khắc, hao tài vì quyết đoán sai, tình cảm trắc trở; gặp Phá Quân hãm thì phá tài.",
     "Toàn Thư, 《諸星問答論》 '問武曲星所主為何'; 《形性賦》: '武曲乃至剛至毅之星，心性果決'.", "da_doi_chieu"),
    ("Thiên Đồng thủ Mệnh", "Thiên Đồng", "tính cách",
     "Thiên Đồng (天同), phúc tinh thuộc Thủy, dương, thủ Mệnh: ôn hòa, phúc hậu, trọng hưởng thụ, ít tranh đấu; đắc địa thì an nhàn, được hưởng phúc; cần Hóa Quyền, Hóa Lộc kích phát mới có chí tiến thủ mạnh.",
     "Đời sống êm ả, nhân duyên tốt, phúc khí; thành tựu đến từ sự ổn định hơn là tranh đoạt.",
     "Thiên Đồng hãm địa gặp sát tinh: lười biếng, trì trệ, dễ bị động; tại Tuất là 'phản bối' theo Cốt Tủy Phú, cần hóa cát mới quý.",
     "《骨髓賦》: '天同戌宮為反背，丁人化吉主大貴'; Toàn Thư 《諸星問答論》 '問天同星所主若何'.", "da_doi_chieu"),
    ("Liêm Trinh thủ Mệnh", "Liêm Trinh", "tính cách",
     "Liêm Trinh (廉貞), thuộc Hỏa, âm, đào hoa kiêm quan lộc, thủ Mệnh: đa tình, trọng nguyên tắc, có sức hút và khả năng quản lý; đắc địa (Dần Ngọ Thân) thì thanh quý, hãm địa thì thị phi, quan tụng, tình cảm phức tạp.",
     "Đắc địa hội cát: thanh liêm, có địa vị, nhân duyên tốt. Hãm địa gặp sát: dễ vướng pháp lý, tình cảm rắc rối.",
     "Liêm Trinh hãm địa gặp Thất Sát ('Liêm Sát'), Kình Đà, Hóa Kỵ: cổ thư cảnh báo hình thương, tù ngục ('刑囚夾印' khi kèm Thiên Tướng bị kẹp).",
     "《太微賦》: '刑囚夾印，刑杖惟司'; Toàn Thư 《諸星問答論》 '問廉貞所主若何'.", "da_doi_chieu"),
    ("Thiên Phủ thủ Mệnh", "Thiên Phủ", "tài lộc",
     "Thiên Phủ (天府), kho tàng thuộc Thổ, dương, thủ Mệnh: ổn trọng, bao dung, giỏi quản lý và tích lũy tài sản; là 'tài khố' nên hợp quản lý tài chính, bất động sản; cần cát tinh hội chiếu để kho có của.",
     "Tài sản tích lũy bền, đời sống sung túc, khả năng quản trị tốt.",
     "Thiên Phủ gặp Địa Không, Địa Kiếp: 'kho trống' — có vị thế mà tài hao, tích lũy khó; gặp sát tinh thì bảo thủ, trì trệ.",
     "《太微賦》: '金星專司財庫，最怕空亡' (tài khố sợ nhất Không Vong); Toàn Thư 《諸星問答論》 '問天府所主若何'.", "da_doi_chieu"),
    ("Thái Âm thủ Mệnh", "Thái Âm", "tài lộc",
     "Thái Âm (太陰), thuộc Thủy, âm, chủ phú (tài sản), thủ Mệnh: ôn nhu, tinh tế, giỏi tích lũy; đắc địa (Dậu đến Sửu, sáng nhất tại Tý 'Thủy trừng quế ngạc', tại Hợi 'Nguyệt lãng thiên môn') thì phú quý; hãm địa (Dần đến Mùi) thì đa sầu, tài tụ tán thất thường.",
     "Đắc địa: phú quý, tài sản bền, hợp tích lũy, bất động sản. Hãm địa: bất an, cần cát hóa cứu giải.",
     "Thái Âm hãm địa gặp Hóa Kỵ, sát tinh: tổn tài, sức khỏe và quan hệ với mẹ/vợ trắc trở; 'Nhật Nguyệt phản bối' giảm phúc.",
     "《太微賦》: '太陰居子，號曰水澄桂萼，得清要之職，忠諫之材'; 《骨髓賦》: '月朗天門進爵封侯'.", "da_doi_chieu"),
    ("Tham Lang thủ Mệnh", "Tham Lang", "tính cách",
     "Tham Lang (貪狼), thuộc Thủy đới Mộc, dương, đào hoa và dục vọng, thủ Mệnh: đa tài đa nghệ, khéo giao tế, ham học hỏi lẫn hưởng thụ; đắc địa (Thìn Tuất Sửu Mùi) thì phát đạt, gặp Hỏa Tinh/Linh Tinh đắc địa thành cách phát bạo (Hỏa Tham/Linh Tham).",
     "Đa tài, giao tế giỏi, có khả năng phát đạt lớn khi đắc địa hội cát; hợp kinh doanh, nghệ thuật, ngoại giao.",
     "Tham Lang hãm địa gặp sát tinh, Hóa Kỵ: sa đà hưởng lạc, đào hoa thị phi; tại Hợi Tý là 'phiếm thủy đào hoa' theo Thái Vi Phú.",
     "《太微賦》: '貪居亥子，名為泛水桃花'; 《骨髓賦》: '貪狼火星居廟旺名鎮諸邦'.", "da_doi_chieu"),
    ("Cự Môn thủ Mệnh", "Cự Môn", "tính cách",
     "Cự Môn (巨門), ám tinh thuộc Thủy, âm, chủ khẩu thiệt, thủ Mệnh: giỏi ăn nói nhưng hay nghi ngờ, dễ thị phi; đắc địa (Dần Thân Tý Ngọ) và hóa Lộc/Khoa thì thành tài biện luận, giáo dục, nghiên cứu; tại Tý Ngọ là cách 'Thạch trung ẩn ngọc'.",
     "Đắc địa hóa cát: tài ăn nói, học thuật, danh tiếng nhờ ngôn ngữ. Hãm địa: thị phi, khẩu thiệt.",
     "Cự Môn hãm địa (Thìn Tuất Sửu Mùi) gặp Hóa Kỵ, sát tinh: thị phi nặng, kiện tụng, cô độc; cổ thư gọi Thìn Tuất là hãm địa của Cự Môn.",
     "《骨髓賦》: '子午巨門石中隱玉'; '巨門辰戌為陷地，辛人化吉祿崢嶸'.", "da_doi_chieu"),
    ("Thiên Tướng thủ Mệnh", "Thiên Tướng", "sự nghiệp",
     "Thiên Tướng (天相), ấn tinh thuộc Thủy, dương, thủ Mệnh: trung hậu, trọng tín nghĩa, đoan chính, giỏi phò tá; là sao phụ tá nên cần chính tinh mạnh (Tử Vi, Thiên Phủ) hội chiếu mới tự lập lớn; bị Kình Đà hoặc Liêm Trinh kẹp hai bên là 'Hình tù giáp ấn' bất lợi.",
     "Tín nghĩa, khả năng phụ tá và quản lý hành chính tốt; thành tựu bền khi có sao mạnh hội chiếu.",
     "Thiên Tướng bị Kình Dương, Đà La hoặc Liêm Trinh giáp hai cung kề: '刑囚夾印' — dễ vướng pháp lý, thị phi; gặp sát tinh thì mất tín nghĩa.",
     "《太微賦》: '刑囚夾印，刑杖惟司'; 《骨髓賦》: '天府天相乃為衣祿之神'.", "da_doi_chieu"),
    ("Thiên Lương thủ Mệnh", "Thiên Lương", "thọ",
     "Thiên Lương (天梁), ấm tinh thuộc Thổ đới Mộc, dương, thủ Mệnh: nhân hậu, thanh cao, chủ che chở và giải nạn, hợp nghề y, giáo dục, giám sát; đắc địa (Ngọ, Thìn Tuất Sửu Mùi) thì thọ, gặp nạn có người cứu; đôi khi cô cao, khó gần.",
     "Phúc thọ, khả năng giải nạn, hợp nghề giúp người; đời sống thanh cao.",
     "Thiên Lương hãm địa gặp sát tinh: cô độc, thanh cao quá mức thành khó hòa nhập; gặp Thiên Mã hãm thì phiêu bạt ('Thiên Lương ngộ mã' cổ thư chê).",
     "《骨髓賦》: '梁居午位官資清顯'; Toàn Thư 《諸星問答論》 '問天梁星所主若何'.", "da_doi_chieu"),
    ("Thất Sát thủ Mệnh", "Thất Sát", "sự nghiệp",
     "Thất Sát (七殺), tướng tinh thuộc Kim đới Hỏa, dương, thủ Mệnh: quyết liệt, uy nghiêm, dám khai sáng; đắc địa (Dần Thân Tý Ngọ) hội cát tinh và Hóa Quyền/Lộc thì quyền quý, hợp quân sự, quản trị, cạnh tranh; hãm địa gặp sát thì hình thương, cô độc.",
     "Đắc địa hội cát: uy quyền, thành tựu lớn nhờ quyết đoán. Hãm địa gặp sát: biến động, hình thương.",
     "Thất Sát hãm địa gặp Kình Đà Hỏa Linh, Hóa Kỵ: cổ thư cảnh báo tai nạn, cô độc; 'Thất Sát lâm thân mệnh gia ác sát' là điềm hung trong Thái Vi Phú.",
     "《骨髓賦》: '七殺朝鬥爵祿榮昌'; 《太微賦》: '七殺臨於身命加惡殺，必定死亡' (lời cổ thư, cần hiểu theo mức độ hội sát).", "da_doi_chieu"),
    ("Phá Quân thủ Mệnh", "Phá Quân", "sự nghiệp",
     "Phá Quân (破軍), hao tinh thuộc Thủy, âm, thủ Mệnh: mạnh mẽ, thích phá cũ lập mới, đời nhiều biến động; đắc địa (Tý Ngọ) hóa Quyền/Lộc thì khai sáng thành công; hãm địa thì hao tán, tiên phá hậu thành.",
     "Khả năng đổi mới và tiên phong mạnh; thành tựu sau biến động khi đắc địa hóa cát.",
     "Phá Quân hãm địa gặp sát tinh, Không Kiếp: hao tài, phá sản, đời lênh đênh; tại Mão Dậu hãm địa cổ thư chê là không thanh.",
     "《骨髓賦》: '子午破軍加官進祿'; 《十二宮諸星失陷貧賤論》: '破軍卯酉不為清'.", "da_doi_chieu"),
]
for ten, sao, lv, phat, ket, pha, nguon, tc in _THU_MENH:
    R("chinh_tinh", ten, phat,
      {"loai": "sao_thu_cung", "sao": sao, "cung": "Mệnh"},
      ket, lv, pha, nguon, tc, True,
      f"sao in sao_tai_cung(la_so, 'Mệnh') and sao == '{sao}'")

# Tổ hợp chính tinh (8 luật)
R("chinh_tinh", "Tử Phủ đồng cung",
  "Tử Vi và Thiên Phủ đồng cung (chỉ tại Dần hoặc Thân theo vòng sao): đế tinh gặp kho tàng, cổ thư gọi 'Tử Phủ đồng cung, chung thân phúc hậu' — vừa quý vừa phú, nền tảng vững.",
  {"loai": "sao_dong_cung", "sao": ["Tử Vi", "Thiên Phủ"], "cung": "Mệnh"},
  "Quý phú song toàn, nền tảng sự nghiệp và tài sản vững; phát huy mạnh nhất khi có Tả Hữu, Xương Khúc hội chiếu.",
  "sự nghiệp",
  "Đồng cung tại Dần/Thân nhưng gặp Không Kiếp, sát tinh xung phá: kho trống, quý mà không phú; thiếu cát tinh phò tá thì giảm cách.",
  "《骨髓賦》: '紫府同宮終身福厚'.", "da_doi_chieu", True,
  "set(['Tử Vi','Thiên Phủ']) <= set(sao_tai_cung(la_so,'Mệnh'))")
R("chinh_tinh", "Tử Tướng đồng cung/đối chiếu",
  "Tử Vi gặp Thiên Tướng (đồng cung tại Thìn Tuất, hoặc hội chiếu): đế tinh có ấn tinh phò tá, chủ quý hiển, có địa vị quản lý; Tử Vi cư Thìn Tuất gặp Phá Quân đối chiếu thì 'phú nhi bất quý, hữu hư danh' theo Cốt Tủy Phú nếu thiếu cát tinh.",
  {"loai": "sao_hoi_chieu", "sao": ["Tử Vi", "Thiên Tướng"], "cung": "Mệnh"},
  "Có địa vị và khả năng quản lý; quý hiển khi hội thêm cát tinh, Hóa Quyền/Khoa.",
  "sự nghiệp",
  "Tử Vi Thìn Tuất gặp Phá Quân xung chiếu mà không có cát tinh cứu: phú mà hư danh; Thiên Tướng bị giáp Kình Đà/Liêm Trinh thì phá cách.",
  "《骨髓賦》: '紫微辰戌遇破軍，富而不貴有虛名'; 《太微賦》: '刑囚夾印，刑杖惟司'.", "da_doi_chieu", True,
  "set(['Tử Vi','Thiên Tướng']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("chinh_tinh", "Cơ Nguyệt Đồng Lương hội chiếu",
  "Thiên Cơ, Thái Âm, Thiên Đồng, Thiên Lương hội chiếu tam phương tứ chính của Mệnh (Cơ Nguyệt Đồng Lương): tổ hợp văn nhã, phúc hậu, hợp công chức, giáo dục, hành chính; cổ thư: 'Cơ Nguyệt Đồng Lương tác lại nhân' — làm quan lại, công chức ổn định.",
  {"loai": "sao_hoi_chieu", "sao": ["Thiên Cơ", "Thái Âm", "Thiên Đồng", "Thiên Lương"], "cung": "Mệnh"},
  "Hợp nghề công chức, giáo dục, hành chính; đời ổn định, phúc hậu; phát đạt hơn khi có Hóa Lộc/Khoa, Xương Khúc hội chiếu.", "sự nghiệp",
  "Bốn sao đều hãm địa hoặc gặp sát tinh, Hóa Kỵ xung phá: phúc giảm, dễ an phận, trì trệ; Thái Âm hãm địa thì tài phúc giảm.",
  "《骨髓賦》: '機月同梁作吏人'.", "da_doi_chieu", True,
  "set(['Thiên Cơ','Thái Âm','Thiên Đồng','Thiên Lương']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("chinh_tinh", "Sát Phá Tham hội chiếu",
  "Thất Sát, Phá Quân, Tham Lang hội chiếu tam phương tứ chính của Mệnh (Sát Phá Tham): tổ hợp khai sáng, biến động, hợp cạnh tranh, kinh doanh, quân sự; cổ thư: 'Thất Sát Phá Quân nghi xuất ngoại' — hợp lập nghiệp xa nhà, tiên phá hậu thành.",
  {"loai": "sao_hoi_chieu", "sao": ["Thất Sát", "Phá Quân", "Tham Lang"], "cung": "Mệnh"},
  "Khả năng khai sáng và cạnh tranh mạnh; thành tựu lớn khi đắc địa, có Hóa Quyền/Lộc; đời nhiều biến động, hợp xuất ngoại lập nghiệp.", "sự nghiệp",
  "Ba sao hãm địa gặp thêm Kình Đà Hỏa Linh, Không Kiếp: biến động thành phá tán, hình thương; thiếu Hóa Quyền/Lộc thì khó tụ tài.",
  "《骨髓賦》: '七殺破軍宜出外，機月同梁作吏人'.", "da_doi_chieu", True,
  "set(['Thất Sát','Phá Quân','Tham Lang']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("chinh_tinh", "Cự Nhật đồng cung/đối chiếu",
  "Cự Môn gặp Thái Dương (đồng cung tại Dần Thân, hoặc đối chiếu): Thái Dương hóa giải ám tính của Cự Môn, chủ quý hiển, danh tiếng nhờ ngôn ngữ, ngoại giao; cổ thư: 'Cự Nhật đồng cung, quan phong tam đại'.",
  {"loai": "sao_hoi_chieu", "sao": ["Cự Môn", "Thái Dương"], "cung": "Mệnh"},
  "Quý hiển, tài ăn nói và danh tiếng tốt; hợp ngoại giao, truyền thông, giáo dục; mạnh nhất khi Thái Dương đắc địa, có Hóa Lộc/Khoa.", "sự nghiệp",
  "Thái Dương hãm địa hoặc Hóa Kỵ: Cự Môn ám tính không được giải, thị phi; Cự Môn hãm địa gặp sát tinh thì phá cách.",
  "《骨髓賦》: '巨日同宮官封三代'; 《十二宮諸星得地富貴論》: '寅宮最喜逢陽巨'.", "da_doi_chieu", True,
  "set(['Cự Môn','Thái Dương']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("chinh_tinh", "Nhật Nguyệt đồng cung",
  "Thái Dương và Thái Âm đồng cung (Sửu Mùi): Nhật Nguyệt cùng sáng, chủ quý phú song toàn khi đắc địa hội cát; tại Sửu là cách 'Nhật Nguyệt đồng lâm' cổ thư khen; cần xem sinh ban ngày hay ban đêm để định sao nào mạnh hơn.",
  {"loai": "sao_dong_cung", "sao": ["Thái Dương", "Thái Âm"], "cung": "Mệnh"},
  "Quý phú song toàn, danh tiếng và tài sản đều có; phát huy khi có Hóa Khoa/Lộc, Xương Khúc hội chiếu.", "sự nghiệp",
  "Nhật Nguyệt đồng cung mà gặp sát tinh, Hóa Kỵ xung phá: danh tài đều tổn; sinh giờ không hợp (Dương hãm ban đêm, Âm hãm ban ngày) thì giảm sáng.",
  "《骨髓賦》: '日月同臨官居侯伯'; 《定貴局》: '日月同臨'.", "da_doi_chieu", True,
  "set(['Thái Dương','Thái Âm']) <= set(sao_tai_cung(la_so,'Mệnh'))")
R("chinh_tinh", "Nhật Nguyệt phản bối",
  "Thái Dương hãm địa (Tuất đến Sửu) và Thái Âm hãm địa (Dần đến Mùi) cùng lúc, tức Nhật Nguyệt đều mất sáng: cổ thư kiêng nhất 'Nhật Nguyệt tối hiềm phản bối' — chủ danh tài đều khó, lao tâm, cần cát tinh và Hóa Khoa/Lộc cứu giải mới giảm hung.",
  {"loai": "nhat_nguyet_phan_boi"},
  "Danh vị và tài lộc đều trắc trở, dễ lao tâm; cần Hóa Khoa, Hóa Lộc, cát tinh hội chiếu để cứu giải, hợp nghề kỹ thuật, nghiên cứu kín đáo hơn là công chúng.",
  "sự nghiệp",
  "Một trong hai sao đắc địa hoặc được Hóa Lộc/Khoa, cát tinh hội chiếu mạnh: phản bối được giải một phần; mệnh có chính tinh mạnh khác (Tử Phủ) hội chiếu thì giảm hung rõ.",
  "《太微賦》: '日月最嫌反背'; 《骨髓賦》: '日月最嫌反背乃為失輝'.", "da_doi_chieu", True,
  "trang_thai_sao('Thái Dương', chi('Thái Dương'))=='ham' and trang_thai_sao('Thái Âm', chi('Thái Âm'))=='ham'")
R("chinh_tinh", "Vũ Tham đồng cung",
  "Vũ Khúc và Tham Lang đồng cung (Sửu Mùi, hoặc đối chiếu Thìn Tuất): tài tinh gặp đào hoa đa tài, chủ phát tài nhờ giao tế, kinh doanh; cổ thư: 'Tham Vũ đồng hành, uy trấn biên di' khi đắc địa hội cát; tại Sửu Mùi là 'Tham Vũ mộ trung cư, tam thập tài phát phúc' — phát muộn sau 30.",
  {"loai": "sao_hoi_chieu", "sao": ["Vũ Khúc", "Tham Lang"], "cung": "Mệnh"},
  "Khả năng phát tài nhờ kinh doanh, giao tế; phát đạt muộn mà bền khi tại mộ địa (Sửu Mùi Thìn Tuất) hội cát.", "tài lộc",
  "Vũ Tham hãm địa gặp sát tinh, Hóa Kỵ: tài tụ tán, đào hoa thị phi; thiếu Hóa Lộc/Quyền thì khó phát lớn.",
  "《骨髓賦》: '貪武同行威鎮邊夷'; '貪武墓中居三十才發福'.", "da_doi_chieu", True,
  "set(['Vũ Khúc','Tham Lang']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")

# ===================== NHÓM phu_tinh (16 luật) =====================
R("phu_tinh", "Tả Phù Hữu Bật hội chiếu Mệnh",
  "Tả Phù (左輔) và Hữu Bật (右弼) hội chiếu tam phương tứ chính của Mệnh: trợ lực và quý nhân phò tá, tăng sức cho chính tinh, đặc biệt Tử Vi, Thiên Phủ; cổ thư: 'Tử Vi Thiên Phủ toàn y phụ bật chi công'.",
  {"loai": "sao_hoi_chieu", "sao": ["Tả Phù", "Hữu Bật"], "cung": "Mệnh"},
  "Có quý nhân và trợ lực, chính tinh Mệnh phát huy tối đa; hợp làm việc nhóm, được đề bạt.", "sự nghiệp",
  "Chỉ một trong hai sao hội chiếu mà sao còn lại gặp sát tinh: trợ lực yếu; Tả Hữu gặp Không Kiếp thì trợ lực hư hao.",
  "《太微賦》: '紫微天府全依輔弼之功'; 《定貴局》: '輔弼拱主'.", "da_doi_chieu", True,
  "set(['Tả Phù','Hữu Bật']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("phu_tinh", "Tả Hữu giáp Mệnh",
  "Tả Phù và Hữu Bật nằm ở hai cung kề hai bên cung Mệnh (giáp Mệnh): thế 'phụ bật giáp đế' cổ thư gọi là thượng phẩm khi Mệnh có Tử Vi; trợ lực trực tiếp và bền.",
  {"loai": "sao_giap_cung", "sao": ["Tả Phù", "Hữu Bật"], "cung": "Mệnh"},
  "Quý nhân phò tá sát sao, địa vị vững; với Tử Vi thủ Mệnh là cách 'phụ bật giáp đế' thượng phẩm.", "sự nghiệp",
  "Hai cung kề đồng thời có sát tinh (Kình Đà Hỏa Linh) giáp: trợ lực bị sát khí lấn, giảm cát; Mệnh vô chính diệu mà chỉ có Tả Hữu giáp thì vẫn cần đối cung có sao mạnh.",
  "《太微賦》: '輔弼夾帝為上品'.", "da_doi_chieu", True,
  "chi('Tả Phù') in cung_ke(chi_cua_cung('Mệnh')) and chi('Hữu Bật') in cung_ke(chi_cua_cung('Mệnh'))")
R("phu_tinh", "Văn Xương Văn Khúc hội chiếu Mệnh",
  "Văn Xương (文昌) và Văn Khúc (文曲) hội chiếu Mệnh: văn học, khoa cử, tài nghệ, danh tiếng học thuật; cổ thư: 'Lộc văn củng mệnh, quý nhi thả hiền' khi kèm Hóa Lộc; Xương Khúc giáp Mệnh là cách 'Xương Khúc giáp trì' quý hiển.",
  {"loai": "sao_hoi_chieu", "sao": ["Văn Xương", "Văn Khúc"], "cung": "Mệnh"},
  "Học vấn và tài nghệ tốt, danh tiếng văn học; hợp giáo dục, văn chương, nghệ thuật, thi cử.", "sự nghiệp",
  "Xương Khúc hóa Kỵ (can Tân Xương Kỵ, can Kỷ Khúc Kỵ): trắc trở văn thư, thi cử, thị phi giấy tờ; gặp sát tinh thì văn tài bị phá.",
  "《太微賦》: '祿文拱命，貴而且賢'; 《骨髓賦》: '昌曲夾墀男命貴而且顯'.", "da_doi_chieu", True,
  "set(['Văn Xương','Văn Khúc']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("phu_tinh", "Thiên Khôi Thiên Việt hội chiếu Mệnh",
  "Thiên Khôi (天魁) và Thiên Việt (天鉞) hội chiếu Mệnh: quý nhân, cơ hội và đề bạt; cổ thư: 'Khôi Việt đồng hành, vị cư đài phụ'; một sao thủ Mệnh một sao hội chiếu là 'tọa quý hướng quý'.",
  {"loai": "sao_hoi_chieu", "sao": ["Thiên Khôi", "Thiên Việt"], "cung": "Mệnh"},
  "Quý nhân trợ giúp, cơ hội thăng tiến, danh vị tốt; hợp vị trí cần đề bạt, thi cử.", "sự nghiệp",
  "Khôi Việt gặp Không Kiếp, sát tinh: quý nhân hư, cơ hội đến rồi mất; chỉ một sao hội chiếu thì lực yếu hơn.",
  "《太微賦》: '魁鉞同行，位居臺輔'; 《定貴局》: '坐貴向貴'.", "da_doi_chieu", True,
  "set(['Thiên Khôi','Thiên Việt']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("phu_tinh", "Lộc Tồn thủ Mệnh/Tài Bạch",
  "Lộc Tồn (祿存) thủ cung Mệnh hoặc Tài Bạch: tài lộc bền, tích lũy, phúc thọ; cổ thư: 'Lộc Tồn thủ vu điền tài, đôi kim tích ngọc'; nhưng Lộc Tồn luôn bị Kình Dương Đà La kẹp hai bên nên vừa có lộc vừa có áp lực cạnh tranh.",
  {"loai": "sao_thu_cung_bat_ky", "sao": "Lộc Tồn", "cung": ["Mệnh", "Tài Bạch"]},
  "Tài lộc bền vững, khả năng tích lũy tốt, phúc thọ; hợp tích sản, bất động sản.", "tài lộc",
  "Lộc Tồn gặp Địa Không Địa Kiếp đồng cung/xung chiếu: 'Lộc phùng xung phá, cát xứ tàng hung' — lộc bị phá, hao tán; gặp Hóa Kỵ xung chiếu cũng giảm lộc.",
  "《太微賦》: '祿存守於田財，堆金積玉'; '祿逢沖破，吉處藏兇'.", "da_doi_chieu", True,
  "chi('Lộc Tồn') in [chi_cua_cung(c) for c in ['Mệnh','Tài Bạch']]")
R("phu_tinh", "Thiên Mã hội Lộc (Lộc Mã giao trì)",
  "Thiên Mã (天馬) gặp Lộc Tồn hoặc Hóa Lộc đồng cung/hội chiếu tam phương: 'Lộc Mã giao trì' — phát tài nhờ di chuyển, đi xa, kinh doanh lưu động; cổ thư: 'Lộc Mã tối hỷ giao trì'.",
  {"loai": "loc_ma"},
  "Tài lộc đến từ di chuyển, xuất ngoại, kinh doanh xa; càng động càng phát.", "tài lộc",
  "Thiên Mã gặp Địa Không Địa Kiếp: 'Mã ngộ không vong, chung thân bôn tẩu' — chạy ngược xuôi mà không tụ tài; Mã gặp Hóa Kỵ xung chiếu cũng giảm phát.",
  "《太微賦》: '祿馬最喜交馳'; '馬遇空亡，終身奔走'.", "da_doi_chieu", True,
  "chi('Thiên Mã') in cac_cung_hoi_chieu(chi('Lộc Tồn')) or hoa_tai_cung('Hóa Lộc', chi('Thiên Mã'))")
R("phu_tinh", "Kình Dương đắc địa",
  "Kình Dương (擎羊) tại Thìn Tuất Sửu Mùi (tứ mộ, đắc địa): sát tinh đắc địa hóa thành uy quyền, quyết liệt có kiểm soát; gặp Thiên Mã là 'Mã đầu đới kiếm' chủ uy quyền quân sự; cổ thư định 'Dương nhận nhập miếu' là quý cách khi gặp cát tinh.",
  {"loai": "sao_tai_chi", "sao": "Kình Dương", "chi": ["Thìn", "Tuất", "Sửu", "Mùi"]},
  "Uy quyền, quyết đoán, hợp quân sự, pháp luật, cạnh tranh; sát khí được chế hóa thành sức mạnh.", "sự nghiệp",
  "Kình Dương hãm địa (Tý Ngọ Mão Dậu) gặp thêm sát tinh: hình thương, tai nạn, thị phi pháp lý; tại Mệnh/Thân càng nặng.",
  "《太微賦》: '馬頭帶劍，鎮衛邊疆'; 《定貴局》: '羊刃入廟'.", "da_doi_chieu", True,
  "CHI[chi('Kình Dương')] in ['Thìn','Tuất','Sửu','Mùi']")
R("phu_tinh", "Kình Dương hãm địa thủ Mệnh",
  "Kình Dương hãm địa (Tý Ngọ Mão Dậu) thủ Mệnh hoặc Thân: hình thương, cạnh tranh gay gắt, dễ tai nạn, phẫu thuật, thị phi pháp lý; cổ thư: 'Kình Dương thân mệnh chi vị khước thụ cô đan'.",
  {"loai": "sao_thu_cung_va_ham", "sao": "Kình Dương", "cung": ["Mệnh"], "chi_ham": ["Tý", "Ngọ", "Mão", "Dậu"]},
  "Cần thận trọng về tai nạn, pháp lý; hợp nghề dùng sát khí có kiểm soát (quân sự, y khoa phẫu thuật) để hóa giải.", "sức khỏe",
  "Kình Dương được cát tinh hội chiếu, chính tinh Mệnh đắc địa hóa Quyền: sát khí được chế, giảm hung, có thể thành uy quyền.",
  "《鬥數準繩》: '擎羊身命之位卻受孤單'.", "da_doi_chieu", True,
  "chi('Kình Dương')==chi_cua_cung('Mệnh') and CHI[chi('Kình Dương')] in ['Tý','Ngọ','Mão','Dậu']")
R("phu_tinh", "Đà La thủ Mệnh/Tật Ách",
  "Đà La (陀羅) thủ Mệnh hoặc Tật Ách: trì trệ, dây dưa, ám tật, thị phi kéo dài; đắc địa (Thìn Tuất Sửu Mùi) thì giảm hung, hóa thành bền bỉ; hãm địa gặp sát tinh thì bệnh mãn tính, trắc trở dai dẳng.",
  {"loai": "sao_thu_cung_bat_ky", "sao": "Đà La", "cung": ["Mệnh", "Tật Ách"]},
  "Sự việc hay dây dưa, chậm trễ; sức khỏe cần chú ý bệnh mãn tính; đắc địa thì bền bỉ thành công muộn.", "sức khỏe",
  "Đà La đắc địa hội cát tinh, Hóa Khoa: trì trệ giảm, thành kiên nhẫn; gặp thêm Hóa Kỵ, sát tinh thì hung tăng.",
  "Toàn Thư, 《諸星問答論》 '問陀羅星所主若何'; 《鬥數準繩》: '羊陀守疾厄，眼目昏肓' (lời cổ thư về tật ách).", "da_doi_chieu", True,
  "chi('Đà La') in [chi_cua_cung(c) for c in ['Mệnh','Tật Ách']]")
R("phu_tinh", "Hỏa Tinh Linh Tinh hội chiếu Mệnh",
  "Hỏa Tinh (火星) và Linh Tinh (鈴星) hội chiếu Mệnh: bộc phát, nóng nảy, đột biến; gặp Tham Lang đắc địa thì thành cách phát bạo, gặp chính tinh hãm địa thì tai họa bất ngờ; cổ thư: 'Hỏa Linh chuyên tác họa' khi hội sát phá cách.",
  {"loai": "sao_hoi_chieu", "sao": ["Hỏa Tinh", "Linh Tinh"], "cung": "Mệnh"},
  "Tính cách nóng vội, đời nhiều đột biến; phát bạo nếu gặp Tham Lang đắc địa, tai họa nếu gặp sao hãm địa.", "sự nghiệp",
  "Hỏa Linh gặp cát tinh, chính tinh đắc địa hóa cát: đột biến hóa thành cơ hội; Hỏa Linh tại cung hãm địa của chính tinh đi cùng thì hung tăng.",
  "《骨髓賦》: '火星鈴星專作禍，劫空傷使禍重重'.", "da_doi_chieu", True,
  "set(['Hỏa Tinh','Linh Tinh']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("phu_tinh", "Địa Không Địa Kiếp giáp Mệnh",
  "Địa Không (地空) và Địa Kiếp (地劫) nằm hai cung kề cung Mệnh (giáp Mệnh) hoặc đồng cung Mệnh: hư hao, phá tài, trắc trở; cổ thư: 'Giáp không giáp kiếp chủ bần tiện'; nhưng gặp cát tinh chế hóa thì hợp tu hành, nghiên cứu huyền học, nghề sáng tạo phá cách.",
  {"loai": "sao_giap_hoac_thu", "sao": ["Địa Không", "Địa Kiếp"], "cung": "Mệnh"},
  "Tài lộc khó tụ, đời nhiều trắc trở hư hao; hợp nghề sáng tạo, huyền học, tu hành nếu có cát tinh chế hóa.", "sự nghiệp",
  "Mệnh có chính tinh đắc địa hóa Lộc/Quyền, cát tinh hội chiếu mạnh: Không Kiếp bị chế, giảm hao; Không Kiếp tại Mão Dậu (tứ chính) cổ thư còn gọi 'Mão Dậu nhị không' có thể phát về tư tưởng.",
  "《骨髓賦》: '夾空夾劫主貧賤'; '卯酉二空聰明發福' (《增補太微賦》).", "da_doi_chieu", True,
  "chi('Địa Không') in cung_ke_hoac_ban(chi_cua_cung('Mệnh')) and chi('Địa Kiếp') in cung_ke_hoac_ban(chi_cua_cung('Mệnh'))")
R("phu_tinh", "Địa Không Địa Kiếp thủ Tài Bạch",
  "Địa Không, Địa Kiếp thủ cung Tài Bạch: tài đến rồi hao, khó tích lũy, dễ phá tài bất ngờ; cổ thư: 'Tài cư không vong' là điềm hao tài; hợp kiếm tiền bằng tư tưởng, nghề lưu động hơn là tích sản cố định.",
  {"loai": "sao_thu_cung_bat_ky_2", "sao": ["Địa Không", "Địa Kiếp"], "cung": ["Tài Bạch"]},
  "Tài lộc tụ tán thất thường, cần quản lý rủi ro; hợp nghề sáng tạo, tư vấn, lưu động.", "tài lộc",
  "Tài Bạch có Vũ Khúc, Thiên Phủ đắc địa hóa Lộc hội chiếu: hao giảm, vẫn tích lũy được; gặp Hóa Lộc tại Tài Bạch thì cứu giải một phần.",
  "《形性賦》: '財源卻怕逢空亡'.", "da_doi_chieu", True,
  "any(chi(s)==chi_cua_cung('Tài Bạch') for s in ['Địa Không','Địa Kiếp'])")
R("phu_tinh", "Xương Khúc hóa Kỵ",
  "Văn Xương hóa Kỵ (can Tân) hoặc Văn Khúc hóa Kỵ (can Kỷ): trắc trở văn thư, thi cử, giấy tờ, thị phi chữ nghĩa; cổ thư: 'Văn Xương Văn Khúc hội Liêm Trinh, táng mệnh thiên niên' là lời nặng khi kèm sát tinh, cần hiểu theo mức hội chiếu.",
  {"loai": "hoa_tai_sao", "sao": ["Văn Xương", "Văn Khúc"], "hoa": "Hóa Kỵ"},
  "Cần cẩn thận giấy tờ, thi cử, hợp đồng; danh tiếng học thuật dễ bị thị phi.", "sự nghiệp",
  "Xương Khúc hóa Kỵ mà đắc địa, có Hóa Khoa hội chiếu: trắc trở giảm, thành cẩn trọng văn thư; gặp cát tinh thì cứu giải.",
  "《骨髓賦》: '文昌文曲會廉貞喪命天年'; bảng Tứ Hóa Toàn Thư 〈安祿權科忌四星變化訣〉.", "da_doi_chieu", True,
  "tu_hoa.get('Văn Xương')=='Hóa Kỵ' or tu_hoa.get('Văn Khúc')=='Hóa Kỵ'")
R("phu_tinh", "Lộc Tồn bị Kình Đà giáp",
  "Lộc Tồn luôn có Kình Dương ở cung sau và Đà La ở cung trước (giáp Lộc Tồn): có lộc nhưng áp lực cạnh tranh, thị phi hai bên; đây là cấu trúc cố định của vòng Lộc Tồn, luận cát hung phải xem Lộc Tồn tại cung nào và có bị Không Kiếp xung phá hay không.",
  {"loai": "loc_ton_giap"},
  "Có tài lộc nhưng kèm áp lực; vị trí Lộc Tồn đắc địa (Mệnh, Tài, Điền) và không bị xung phá thì lộc bền.", "tài lộc",
  "Lộc Tồn gặp Không Kiếp, Hóa Kỵ xung chiếu: lộc bị phá, 'cát xứ tàng hung'; Lộc Tồn tại cung yếu (Nô Bộc) thì lộc khó hưởng trọn.",
  "《太微賦》: '祿逢沖破，吉處藏兇'; cấu trúc an sao Lộc Tồn/Kình Đà theo Toàn Thư quyển hai.", "da_doi_chieu", True,
  "chi('Kình Dương')==(chi('Lộc Tồn')+1)%12 and chi('Đà La')==(chi('Lộc Tồn')-1)%12")
R("phu_tinh", "Thiên Mã thủ Mệnh/Thiên Di",
  "Thiên Mã thủ Mệnh hoặc Thiên Di: đời nhiều di chuyển, đi xa, thay đổi chỗ ở, nghề nghiệp lưu động; cổ thư: 'Thiên Lương ngộ mã' chê phiêu bạt, nhưng Mã gặp Lộc thì phát tài nhờ di chuyển.",
  {"loai": "sao_thu_cung_bat_ky", "sao": "Thiên Mã", "cung": ["Mệnh", "Thiên Di"]},
  "Hợp nghề di chuyển, xuất ngoại, kinh doanh xa; càng động càng có cơ hội khi Mã hội Lộc.", "sự nghiệp",
  "Mã gặp Không Kiếp: bôn ba không tụ tài; Mã gặp sát tinh tại Thiên Di: tai nạn di chuyển, cần thận trọng.",
  "《太微賦》: '馬遇空亡，終身奔走'; 《骨髓賦》: '天梁遇馬女命賤而且淫' (lời cổ thư theo bối cảnh xưa, nay hiểu là phiêu bạt bất định).", "da_doi_chieu", True,
  "chi('Thiên Mã') in [chi_cua_cung(c) for c in ['Mệnh','Thiên Di']]")
R("phu_tinh", "Sát tinh đắc địa chế hóa",
  "Nguyên tắc chế hóa: sát tinh (Kình Đà Hỏa Linh) đắc địa và gặp cát tinh, chính tinh đắc địa thì hung hóa thành uy quyền, quyết đoán; cổ thư: 'Chư hung tại khẩn yếu chi hương tối nghi chế' — hung tinh ở chỗ quan trọng nhất cần được chế hóa.",
  {"loai": "nguyen_tac"},
  "Sát tinh được chế hóa thì thành sức mạnh cạnh tranh, uy quyền; không được chế thì thành hình thương, tai họa.", "sự nghiệp",
  "Sát tinh hãm địa, hội thêm Hóa Kỵ, Không Kiếp: không chế hóa được, hung tăng; chính tinh đi cùng hãm địa thì sát khí lấn át.",
  "《鬥數準繩》: '諸兇在緊要之鄉最宜製'.", "da_doi_chieu", False,
  "# Nguyên tắc định tính: đánh giá miếu hãm của sát tinh + cát tinh hội chiếu; không tự động hóa hoàn toàn")

# ===================== NHÓM tu_hoa (14 luật) =====================
R("tu_hoa", "Hóa Lộc chủ phúc tài",
  "Hóa Lộc (化祿): chủ phúc khí, tài lộc, duyên phận, sự thuận lợi; sao hóa Lộc tại cung nào thì cung đó được tăng phúc tài; cổ thư xếp Hóa Lộc là cát hóa mạnh nhất về tài phúc, nhưng gặp Không Kiếp xung phá thì 'lộc phùng xung phá' giảm cát.",
  {"loai": "hoa_y_nghia", "hoa": "Hóa Lộc"},
  "Cung có Hóa Lộc được tăng tài phúc, thuận lợi, nhân duyên; sao hóa Lộc phát huy mặt cát của sao đó.", "tài lộc",
  "Hóa Lộc gặp Địa Không Địa Kiếp đồng cung/xung chiếu, hoặc sao hóa Lộc hãm địa: lộc hư hao, 'cát xứ tàng hung'.",
  "Toàn Thư, 《諸星問答論》 '問化祿星所主若何'; 《太微賦》: '祿逢沖破，吉處藏兇'.", "da_doi_chieu", False,
  "# Ý nghĩa định tính của hóa; vị trí hóa kiểm được qua tu_hoa_theo_can")
R("tu_hoa", "Hóa Quyền chủ quyền lực",
  "Hóa Quyền (化權): chủ quyền lực, chủ động, quyết đoán, địa vị; sao hóa Quyền tại cung nào thì cung đó tăng sức chủ động và uy quyền; gặp cát tinh thì quyền quý, gặp sát tinh thì tranh quyền, áp lực.",
  {"loai": "hoa_y_nghia", "hoa": "Hóa Quyền"},
  "Tăng quyền chủ động và địa vị ở cung có Hóa Quyền; hợp vị trí lãnh đạo, quản lý.", "sự nghiệp",
  "Hóa Quyền gặp sát tinh, Hóa Kỵ xung chiếu: tranh quyền, áp lực, dễ xung đột; sao hóa Quyền hãm địa thì quyền hư.",
  "Toàn Thư, 《諸星問答論》 '問化權星所主若何'.", "da_doi_chieu", False,
  "# Ý nghĩa định tính của hóa")
R("tu_hoa", "Hóa Khoa chủ danh tiếng",
  "Hóa Khoa (化科): chủ danh tiếng, học vấn, văn thư, sự thanh nhã và khả năng giải nạn nhẹ; sao hóa Khoa tại cung nào thì cung đó tăng danh tiếng và sự công nhận; cổ thư: 'Khoa minh lộc ám, vị liệt tam đài' khi Khoa Lộc cùng hội.",
  {"loai": "hoa_y_nghia", "hoa": "Hóa Khoa"},
  "Danh tiếng, học vấn, văn thư thuận lợi ở cung có Hóa Khoa; có tác dụng giảm nhẹ hung của sát tinh đi cùng.", "sự nghiệp",
  "Hóa Khoa gặp sát tinh nặng, sao hóa Khoa hãm địa: danh tiếng trắc trở, 'Khoa tinh cư ư hãm địa, đăng hỏa tân cần' — học hành vất vả.",
  "《骨髓賦》: '科明祿暗位列三臺'; 《鬥數發微論》: '科星居於陷地，燈火辛勤'.", "da_doi_chieu", False,
  "# Ý nghĩa định tính của hóa")
R("tu_hoa", "Hóa Kỵ chủ chấp trước trắc trở",
  "Hóa Kỵ (化忌): chủ chấp trước, trắc trở, thị phi, hao tổn ở cung sao hóa Kỵ tọa thủ; là nơi đương số quan tâm nhất nhưng cũng dễ vướng mắc nhất; cổ thư: 'Kỵ ám đồng cư thân mệnh tật ách, trầm khốn ô doanh' khi Kỵ tại Mệnh/Tật Ách kèm sao ám.",
  {"loai": "hoa_y_nghia", "hoa": "Hóa Kỵ"},
  "Cung có Hóa Kỵ là trọng điểm trắc trở và chấp trước; cần xem sao hóa Kỵ miếu hãm và cát tinh cứu giải.", "tính cách",
  "Sao hóa Kỵ đắc địa (miếu vượng) và có Hóa Khoa/Lộc hội chiếu: Kỵ giảm hung, thành chuyên tâm, bền bỉ; Nhật Nguyệt hóa Kỵ đắc địa cổ thư còn luận là cát theo điều kiện riêng.",
  "《太微賦》: '忌暗同居身命疾厄，沈困尪贏'; Toàn Thư 《諸星問答論》 '問化忌星所主若何'.", "da_doi_chieu", False,
  "# Ý nghĩa định tính của hóa; vị trí kiểm được qua tu_hoa_theo_can")
R("tu_hoa", "Hóa Lộc nhập Mệnh/Tài/Quan",
  "Hóa Lộc nhập cung Mệnh, Tài Bạch hoặc Quan Lộc (tam phương tài quan): tài phúc và sự nghiệp thuận lợi, cổ thư: 'Xuất thế vinh hoa, Quyền Lộc thủ tài quan chi vị'; song Lộc (Lộc Tồn + Hóa Lộc cùng hội) càng mạnh.",
  {"loai": "hoa_tai_cung", "hoa": "Hóa Lộc", "cung": ["Mệnh", "Tài Bạch", "Quan Lộc"]},
  "Tài phúc, sự nghiệp thuận lợi, dễ phát đạt; song Lộc hội chiếu là cách phú quý.", "tài lộc",
  "Hóa Lộc tại tam phương tài quan nhưng gặp Không Kiếp xung phá, Hóa Kỵ xung chiếu: lộc bị phá, phát rồi hao.",
  "《骨髓賦》: '出世榮華權祿守財官之位'.", "da_doi_chieu", True,
  "chi(sao_hoa('Hóa Lộc')) in [chi_cua_cung(c) for c in ['Mệnh','Tài Bạch','Quan Lộc']]")
R("tu_hoa", "Hóa Quyền nhập Mệnh/Quan Lộc",
  "Hóa Quyền nhập Mệnh hoặc Quan Lộc: quyền chủ động và địa vị trong sự nghiệp, hợp lãnh đạo, quản lý; Quyền Lộc cùng hội tam phương là cách 'Quyền Lộc sinh phùng' quý hiển khi đắc địa.",
  {"loai": "hoa_tai_cung", "hoa": "Hóa Quyền", "cung": ["Mệnh", "Quan Lộc"]},
  "Địa vị và quyền chủ động trong sự nghiệp mạnh; hợp vị trí quản lý, lãnh đạo.", "tài lộc",
  "Hóa Quyền gặp sát tinh, Hóa Kỵ xung chiếu: tranh quyền, áp lực; sao hóa Quyền hãm địa thì quyền không thực.",
  "《定貴局》: '權祿生逢'.", "da_doi_chieu", True,
  "chi(sao_hoa('Hóa Quyền')) in [chi_cua_cung(c) for c in ['Mệnh','Quan Lộc']]")
R("tu_hoa", "Hóa Khoa nhập Mệnh/Quan Lộc",
  "Hóa Khoa nhập Mệnh hoặc Quan Lộc: danh tiếng, học vấn, văn thư thuận lợi, hợp thi cử, nghề văn hóa giáo dục; Khoa Quyền Lộc cùng củng tam phương là cách 'Khoa Quyền Lộc củng, danh dự chiêu chương'.",
  {"loai": "hoa_tai_cung", "hoa": "Hóa Khoa", "cung": ["Mệnh", "Quan Lộc"]},
  "Danh tiếng và học vấn tốt, thi cử thuận lợi; hợp nghề văn hóa, giáo dục, hành chính.", "tài lộc",
  "Hóa Khoa gặp sát tinh nặng, sao hóa Khoa hãm địa: danh tiếng trắc trở, học hành vất vả.",
  "《骨髓賦》: '科權祿拱名譽昭彰'.", "da_doi_chieu", True,
  "chi(sao_hoa('Hóa Khoa')) in [chi_cua_cung(c) for c in ['Mệnh','Quan Lộc']]")
R("tu_hoa", "Hóa Kỵ nhập Mệnh",
  "Hóa Kỵ nhập cung Mệnh: đương số chấp trước, hay lo nghĩ, đời nhiều trắc trở ở phương diện sao hóa Kỵ chủ; cần xem sao hóa Kỵ là sao nào, miếu hãm ra sao và có cát tinh cứu giải hay không; Kỵ nhập Mệnh không tự động là hung tuyệt đối.",
  {"loai": "hoa_tai_cung", "hoa": "Hóa Kỵ", "cung": ["Mệnh"]},
  "Trọng điểm trắc trở nằm ở bản thân, tính cách và hướng đi cuộc đời; chuyên tâm bền bỉ nếu sao hóa Kỵ đắc địa có cát cứu.", "sự nghiệp",
  "Sao hóa Kỵ đắc địa, có Hóa Khoa/Lộc hội chiếu: Kỵ giảm hung rõ; sao hóa Kỵ hãm địa gặp thêm sát tinh: hung tăng, cần thận trọng.",
  "《太微賦》: '忌暗同居身命疾厄，沈困尪贏'; diễn giải theo 《諸星問答論》 về Hóa Kỵ.", "da_doi_chieu", True,
  "chi(sao_hoa('Hóa Kỵ')) == chi_cua_cung('Mệnh')")
R("tu_hoa", "Hóa Kỵ xung chiếu Mệnh",
  "Sao hóa Kỵ nằm ở cung đối diện (Thiên Di) xung chiếu cung Mệnh: trắc trở đến từ bên ngoài, đối tác, môi trường; cổ thư luận Hóa Kỵ xung chiếu nặng hơn Hóa Kỵ hội chiếu tam hợp vì xung là trực tiếp đối đầu.",
  {"loai": "hoa_xung_chieu", "hoa": "Hóa Kỵ", "cung": "Mệnh"},
  "Trắc trở từ bên ngoài, đối tác, thị phi đối đầu; cần cát tinh tại Mệnh để chống đỡ.", "sự nghiệp",
  "Mệnh có chính tinh đắc địa, Hóa Lộc/Khoa hội chiếu: xung Kỵ được chế; sao hóa Kỵ đắc địa thì lực xung giảm.",
  "Nguyên tắc xung chiếu trong 《鬥數發微論》: '對照兮詳兇詳吉'; diễn giải kiến thức chung về Hóa Kỵ xung chiếu.", "dien_giai", True,
  "chi(sao_hoa('Hóa Kỵ')) == (chi_cua_cung('Mệnh')+6)%12")
R("tu_hoa", "Hóa Kỵ nhập Tật Ách",
  "Hóa Kỵ nhập cung Tật Ách: sức khỏe là trọng điểm cần chú ý, bệnh tật liên quan sao hóa Kỵ (ví dụ Cự Môn Kỵ: họng, miệng; Thiên Cơ Kỵ: thần kinh, gan); cổ thư: 'Tật Ách phùng Kỵ định hữu ô doanh'.",
  {"loai": "hoa_tai_cung", "hoa": "Hóa Kỵ", "cung": ["Tật Ách"]},
  "Sức khỏe cần chú ý, nên khám định kỳ; bệnh thường liên quan tính chất sao hóa Kỵ.", "sức khỏe",
  "Tật Ách có Thiên Lương, Hóa Khoa hội chiếu: bệnh được giải nhẹ; sao hóa Kỵ đắc địa thì bệnh nhẹ, dễ chữa.",
  "《鬥數準繩》: '疾厄逢忌定有尪贏'.", "da_doi_chieu", True,
  "chi(sao_hoa('Hóa Kỵ')) == chi_cua_cung('Tật Ách')")
R("tu_hoa", "Song Lộc hội chiếu",
  "Lộc Tồn và Hóa Lộc cùng hội chiếu tam phương tứ chính của Mệnh (song Lộc): tài phúc dồi dào, cổ thư xếp vào phú cách; 'Minh Lộc Ám Lộc' khi một Lộc thủ Mệnh một Lộc ở cung ám hợp cũng là quý cách.",
  {"loai": "song_loc"},
  "Tài phúc mạnh, dễ phú quý; hợp tích sản và kinh doanh.", "tài lộc",
  "Song Lộc gặp Không Kiếp xung phá: 'Lưỡng trùng hoa cái' — lộc bị không kiếp phá, phú hư; cần cát tinh cứu.",
  "《定貴局》: '明祿暗祿'; 《定貧賤局》: '兩重華蓋' (Lộc Tồn Hóa Lộc tọa mệnh ngộ Không Kiếp).", "da_doi_chieu", True,
  "chi('Lộc Tồn') in cac_cung_hoi_chieu(chi_cua_cung('Mệnh')) and chi(sao_hoa('Hóa Lộc')) in cac_cung_hoi_chieu(chi_cua_cung('Mệnh'))")
R("tu_hoa", "Lộc Kỵ đồng cung",
  "Hóa Lộc và Hóa Kỵ đồng cung (hai sao khác nhau cùng một cung, một hóa Lộc một hóa Kỵ): cát hung lẫn lộn, được rồi mất, tài phúc kèm trắc trở; luận phải xem sao nào mạnh hơn theo miếu hãm.",
  {"loai": "loc_ky_dong_cung"},
  "Sự việc ở cung đó cát hung lẫn lộn, thành bại xen kẽ; sao đắc địa hơn sẽ chiếm ưu thế.", "tài lộc",
  "Sao hóa Lộc đắc địa, sao hóa Kỵ hãm địa: cát thắng; ngược lại hung thắng; có Hóa Khoa hội chiếu thì hòa giải.",
  "Diễn giải kiến thức chung từ nguyên tắc cát hung đồng cung trong 《鬥數準繩》: '諸星吉，逢兇也吉。諸星兇，逢吉也兇' (《太微賦》).", "dien_giai", True,
  "chi(sao_hoa('Hóa Lộc')) == chi(sao_hoa('Hóa Kỵ'))")
R("tu_hoa", "Khoa Quyền Lộc củng tam phương",
  "Hóa Khoa, Hóa Quyền, Hóa Lộc cùng hội chiếu tam phương tứ chính của Mệnh: cách 'Khoa Quyền Lộc củng' — danh, quyền, tài đều có, cổ thư: 'Khoa Quyền Lộc củng, định vi ban quế chi cao nhân'.",
  {"loai": "khoa_quyen_loc"},
  "Danh quyền tài song toàn, quý hiển; là một trong các quý cách mạnh nhất của Tứ Hóa.", "tài lộc",
  "Ba hóa hội chiếu nhưng sao hóa đều hãm địa hoặc gặp sát tinh, Hóa Kỵ xung phá: cách giảm mạnh; thiếu một hóa thì chỉ là bán cách.",
  "《骨髓賦》: '科權祿拱名譽昭彰'; 《增補太微賦》: '科權祿拱，定為扳桂之高人'.", "da_doi_chieu", True,
  "all(chi(sao_hoa(h)) in cac_cung_hoi_chieu(chi_cua_cung('Mệnh')) for h in ['Hóa Khoa','Hóa Quyền','Hóa Lộc'])")
R("tu_hoa", "Nhật Nguyệt hóa Kỵ đắc địa giảm hung",
  "Thái Dương hóa Kỵ (can Giáp) đắc địa ban ngày hoặc Thái Âm hóa Kỵ (can Ất) đắc địa ban đêm: cổ thư luận Nhật Nguyệt hóa Kỵ khi đắc địa (miếu vượng) thì giảm hung, thậm chí thành chuyên tâm, danh tiếng nhờ nỗ lực; hãm địa hóa Kỵ mới thật sự hung.",
  {"loai": "nhat_nguyet_hoa_ky"},
  "Nhật Nguyệt hóa Kỵ đắc địa: trắc trở giảm, thành nỗ lực chuyên tâm; hãm địa hóa Kỵ: tổn danh tài, cần cát cứu.", "sự nghiệp",
  "Nhật Nguyệt hóa Kỵ hãm địa gặp thêm sát tinh: hung tăng; đắc địa mà gặp Hóa Khoa hội chiếu thì càng giảm hung.",
  "Diễn giải kiến thức chung; nền cổ thư: 《太微賦》 luận Nhật Nguyệt miếu hãm và 《諸星問答論》 về Hóa Kỵ.", "dien_giai", True,
  "(tu_hoa.get('Thái Dương')=='Hóa Kỵ' and trang_thai_sao('Thái Dương',chi('Thái Dương')) in ('mieu','vuong')) or (tu_hoa.get('Thái Âm')=='Hóa Kỵ' and trang_thai_sao('Thái Âm',chi('Thái Âm')) in ('mieu','vuong'))")

# ===================== NHÓM tam_phuong (8 luật) =====================
R("tam_phuong", "Định nghĩa tam phương tứ chính",
  "Tam phương tứ chính (三方四正) của một cung gồm: bản cung, hai cung tam hợp (cách 4 cung, tức chi+4 và chi+8) và cung đối (xung chiếu, chi+6); luận một cung phải xem cả bốn cung này, cổ thư: 'Phân đối cung chi thể dụng, định tam hợp chi nguyên lưu'.",
  {"loai": "dinh_nghia"},
  "Mọi luận đoán về một cung đều phải xét sao ở bản cung, hai cung tam hợp và cung đối.", "sự nghiệp",
  "Chỉ xem bản cung mà bỏ qua tam phương tứ chính: kết luận thiếu căn cứ, dễ sai; đây là lỗi phương pháp, không phải phá cách của lá số.",
  "《骨髓賦》: '分對宮之體用，定三合之源流'.", "da_doi_chieu", True,
  "tam_phuong_tu_chinh(chi_cung)  # {ban_cung, tam_hop[2], doi_cung}")
R("tam_phuong", "Tam hợp hội chiếu cát tinh",
  "Cát tinh (Tả Hữu, Xương Khúc, Khôi Việt, Lộc Tồn, Hóa Lộc/Khoa/Quyền) ở hai cung tam hợp hội chiếu về cung đang xét: tăng cát cho cung đó, cổ thư: 'Tứ chính cát tinh định vi quý'.",
  {"loai": "tam_hop_cat", "cung": "Mệnh"},
  "Cung được tam hợp cát tinh hội chiếu thì cát tăng, chính tinh phát huy tốt.", "sự nghiệp",
  "Tam hợp cát tinh nhưng bản cung có sát tinh, Hóa Kỵ nặng: cát bị giảm; cát tinh hãm địa (Xương Khúc hóa Kỵ) thì lực yếu.",
  "《鬥數發微論》: '四正吉星定為貴'.", "da_doi_chieu", True,
  "any(s in sao_tam_hop(la_so,'Mệnh') for s in CAT_TINH)")
R("tam_phuong", "Tam hợp hội chiếu sát tinh",
  "Sát tinh (Kình Đà Hỏa Linh, Không Kiếp, Hóa Kỵ) ở hai cung tam hợp hội chiếu về cung đang xét: tăng hung cho cung đó, cổ thư: 'Tam phương sát củng thiểu vi kỳ' — tam phương bị sát tinh củng thì ít thành cách quý.",
  {"loai": "tam_hop_sat", "cung": "Mệnh"},
  "Cung bị tam hợp sát tinh hội chiếu thì trắc trở tăng; cần cát tinh bản cung/đối cung chế hóa.", "sự nghiệp",
  "Sát tinh đắc địa và có cát tinh chế hóa: hung giảm, có thể thành uy quyền; bản cung có chính tinh đắc địa hóa cát mạnh thì chống đỡ được.",
  "《鬥數發微論》: '三方殺拱少為奇'.", "da_doi_chieu", True,
  "any(s in sao_tam_hop(la_so,'Mệnh') for s in SAT_TINH)")
R("tam_phuong", "Cung đối xung chiếu là thể dụng",
  "Cung đối (xung chiếu) là 'thể dụng' của bản cung: sao ở cung đối chiếu thẳng vào bản cung, lực xung chiếu mạnh và trực tiếp; ví dụ Mệnh đối Thiên Di: sao Thiên Di ảnh hưởng trực tiếp tới Mệnh, luận Mệnh không thể bỏ Thiên Di.",
  {"loai": "doi_cung"},
  "Sao cung đối ảnh hưởng trực tiếp, mạnh hơn hội chiếu tam hợp về tính đối đầu; cát thì trợ, hung thì xung phá.", "sự nghiệp",
  "Cung đối vô sao (không chính tinh, không phụ tinh quan trọng): lực xung chiếu yếu, bản cung tự chủ hơn.",
  "《骨髓賦》: '分對宮之體用，定三合之源流'; 《鬥數發微論》: '對照兮詳兇詳吉'.", "da_doi_chieu", True,
  "doi = (chi_cung + 6) % 12")
R("tam_phuong", "Mệnh vô chính diệu mượn đối cung",
  "Cung Mệnh không có chính tinh (Mệnh vô chính diệu): phải mượn chính tinh cung đối (Thiên Di) để luận, đồng thời xem tam hợp; cổ thư: 'Mệnh vô chính diệu, yểu chiết cô bần' là lời nặng khi đối cung cũng yếu và gặp sát tinh; đối cung có sao mạnh cát thì vẫn thành cách (ví dụ Phủ Tướng triều viên).",
  {"loai": "menh_vo_chinh_dieu"},
  "Luận Mệnh bằng chính tinh đối cung + tam hợp; thành bại tùy sao đối cung và cát sát hội chiếu.", "tính cách",
  "Đối cung cũng vô chính diệu hoặc có sao hãm địa gặp sát tinh: cách yếu thật sự; đối cung có Tử Phủ, Nhật Nguyệt đắc địa thì phá được lời hung cổ thư.",
  "《骨髓賦》: '命無正曜，夭折孤貧'; 《定貴局》: '府相朝垣' (Mệnh vô chủ tinh, Phủ cư Quan Lộc, Tướng cư Tài Bạch).", "da_doi_chieu", True,
  "not any(s in CHINH_TINH_14 for s in sao_tai_cung(la_so,'Mệnh'))")
R("tam_phuong", "Giáp cung (hai cung kề)",
  "Hai cung kề hai bên một cung gọi là giáp cung: sao ở giáp cung kẹp cung giữa, tạo thế 'giáp' như Tả Hữu giáp Mệnh (cát), Kình Đà giáp Lộc Tồn (cấu trúc cố định), Không Kiếp giáp Mệnh (hung); cổ thư: 'Giáp quý giáp lộc thiếu nhân tri, giáp không giáp kiếp chủ bần tiện'.",
  {"loai": "giap_cung"},
  "Giáp cát tinh thì cung giữa được trợ; giáp sát tinh/Không Kiếp thì cung giữa bị kẹp hung.", "sự nghiệp",
  "Chỉ một bên giáp, bên kia trống: lực giáp yếu; cung giữa có chính tinh đắc địa mạnh thì chống được giáp hung.",
  "《骨髓賦》: '夾貴夾祿少人知，夾權夾科世所宜'; '夾空夾劫主貧賤，夾羊夾陀為乞丐'.", "da_doi_chieu", True,
  "ke = [(chi_cung-1)%12, (chi_cung+1)%12]")
R("tam_phuong", "Tam hợp cục ngũ hành",
  "Ba cung tam hợp thuộc cùng một cục ngũ hành (Dần Ngọ Tuất Hỏa cục, Thân Tý Thìn Thủy cục, Tỵ Dậu Sửu Kim cục, Hợi Mão Mùi Mộc cục): sao tại tam hợp hợp cục với mệnh cục thì tương sinh tăng cát, khắc cục thì giảm; đây là lớp luận ngũ hành bổ sung cho hội chiếu sao.",
  {"loai": "tam_hop_cuc"},
  "Tam hợp hợp cục sinh mệnh cục: cát tăng; khắc mệnh cục: cần cát tinh bù.", "sự nghiệp",
  "Luận ngũ hành cục mà bỏ qua sao hội chiếu thực tế: kết luận lệch; cổ thư đặt sao hội chiếu làm chính, ngũ hành làm phụ.",
  "《星垣論》 luận ngũ hành các cung; diễn giải kiến thức chung về tam hợp cục.", "dien_giai", True,
  "tam_hop_cuc = {(2,6,10):'Hỏa',(8,0,4):'Thủy',(5,9,1):'Kim',(11,3,7):'Mộc'}")
R("tam_phuong", "Hội chiếu đủ bộ sao thành cách",
  "Một cách cục thường cần đủ bộ sao hội chiếu trong tam phương tứ chính (ví dụ Cơ Nguyệt Đồng Lương đủ bốn sao, Khoa Quyền Lộc đủ ba hóa): thiếu một sao thì chỉ là bán cách, lực giảm rõ; cổ thư luận cách luôn kèm điều kiện 'tam phương tứ chính' hội đủ.",
  {"loai": "du_bo_sao"},
  "Đủ bộ sao hội chiếu mới thành cách trọn vẹn; thiếu sao thì kết luận phải giảm mức.", "sự nghiệp",
  "Đủ bộ sao nhưng sao hãm địa, gặp sát tinh xung phá: cách thành mà bị phá, kết luận giảm; đây là phá cách chứ không phải thiếu cách.",
  "《定貴局》: '科權祿拱' định nghĩa '命三方四正見科權祿'; 《骨髓賦》 các cách đều kèm điều kiện hội chiếu.", "da_doi_chieu", False,
  "# Nguyên tắc phương pháp: kiểm tra đủ bộ sao trong cac_cung_hoi_chieu(chi_cua_cung('Mệnh'))")

# ===================== NHÓM cach_cuc (16 luật) =====================
R("cach_cuc", "Quân Thần Khánh Hội",
  "Quân Thần Khánh Hội (君臣慶會): Tử Vi thủ Mệnh, Tả Phù Hữu Bật đồng cung hoặc hội chiếu, thêm Thiên Tướng, Vũ Khúc, Thái Âm hội chiếu thì càng quý; cổ thư: 'Quân thần khánh hội, tài thiện kinh bang' — vua tôi gặp gỡ, tài giỏi trị nước.",
  {"loai": "cach_quan_than"},
  "Quý hiển, tài lãnh đạo và quản trị lớn, hợp vị trí đứng đầu tổ chức, chính trị, quản lý cấp cao.", "sự nghiệp",
  "Tử Vi hãm địa, thiếu Tả Hữu hội chiếu, gặp sát tinh Không Kiếp xung phá: cách không thành hoặc bị phá, chỉ còn danh hư.",
  "《太微賦》: '君臣慶會，材善經邦'; 《定貴局》: '君臣慶會' định nghĩa Tử Vi Tả Hữu đồng thủ Mệnh.", "da_doi_chieu", True,
  "chi('Tử Vi')==chi_cua_cung('Mệnh') and set(['Tả Phù','Hữu Bật']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("cach_cuc", "Tử Phủ Triều Viên",
  "Tử Phủ Triều Viên (紫府朝垣): Tử Vi và Thiên Phủ ở cung miếu vượng hội chiếu cung Mệnh (Mệnh tại Dần Thân có Tử Phủ đối chiếu, hoặc Mệnh vô chính diệu mà Tử Phủ ở tam phương): cổ thư: 'Tử Phủ triều viên, thực lộc vạn chung'.",
  {"loai": "cach_tu_phu_trieu_vien"},
  "Quý phú song toàn, địa vị và tài sản đều vững; hợp lãnh đạo, quản trị tài chính.", "sự nghiệp",
  "Tử Phủ hãm địa hoặc gặp Không Kiếp, sát tinh xung phá: triều viên bị phá, quý phú giảm; Mệnh có sát tinh nặng thì cách không trọn.",
  "《骨髓賦》: '紫府朝垣食祿萬鐘'; 《定貴局》: '紫府朝垣'.", "da_doi_chieu", True,
  "set(['Tử Vi','Thiên Phủ']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("cach_cuc", "Cơ Nguyệt Đồng Lương cách",
  "Cơ Nguyệt Đồng Lương cách: Thiên Cơ, Thái Âm, Thiên Đồng, Thiên Lương hội chiếu Mệnh, đắc địa và có Hóa Lộc/Khoa, Xương Khúc hội chiếu: cách văn nhã phúc hậu, hợp công chức, giáo dục, hành chính cấp cao; cổ thư: 'Cơ Nguyệt Đồng Lương tác lại nhân'.",
  {"loai": "cach_cndl"},
  "Hợp công chức, giáo dục, hành chính; đời ổn định, phúc hậu, danh tiếng văn nhã.", "sự nghiệp",
  "Bốn sao hãm địa, gặp sát tinh Hóa Kỵ xung phá: cách phá, chỉ còn an phận trì trệ; Thái Âm hãm địa thì tài phúc giảm rõ.",
  "《骨髓賦》: '機月同梁作吏人'; 《十二宮諸星得地富貴論》: '辰戌機梁非小補'.", "da_doi_chieu", True,
  "set(['Thiên Cơ','Thái Âm','Thiên Đồng','Thiên Lương']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("cach_cuc", "Sát Phá Tham cách",
  "Sát Phá Tham cách: Thất Sát, Phá Quân, Tham Lang hội chiếu Mệnh đắc địa, có Hóa Quyền/Lộc: cách khai sáng, cạnh tranh, hợp kinh doanh lớn, quân sự, xuất ngoại; tiên phá hậu thành, phát đạt sau biến động.",
  {"loai": "cach_spt"},
  "Khả năng khai sáng, cạnh tranh mạnh; thành tựu lớn sau biến động, hợp xuất ngoại lập nghiệp.", "sự nghiệp",
  "Ba sao hãm địa gặp Kình Đà Hỏa Linh Không Kiếp: cách phá thành phá tán, hình thương; thiếu Hóa Quyền/Lộc thì khó tụ thành tựu.",
  "《骨髓賦》: '七殺破軍宜出外'; 《增補太微賦》: '如武破廉貪固深謀而貴顯，加羊陀空劫反小誌以孤寒'.", "da_doi_chieu", True,
  "set(['Thất Sát','Phá Quân','Tham Lang']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("cach_cuc", "Lộc Mã giao trì cách",
  "Lộc Mã giao trì cách: Thiên Mã gặp Lộc Tồn hoặc Hóa Lộc đồng cung/hội chiếu tam phương Mệnh, không bị Không Kiếp xung phá: phát tài nhờ di chuyển, đi xa, kinh doanh lưu động; cổ thư: 'Lộc Mã tối hỷ giao trì'.",
  {"loai": "loc_ma"},
  "Tài lộc phát nhờ di chuyển, xuất ngoại, kinh doanh xa; càng động càng phát.", "tài lộc",
  "Mã gặp Không Kiếp: 'Mã lạc không vong' — bôn ba không tụ tài, cách phá; Mã gặp Hóa Kỵ xung chiếu cũng giảm phát.",
  "《太微賦》: '祿馬最喜交馳'; 《定貧賤局》: '馬落空亡'.", "da_doi_chieu", True,
  "chi('Thiên Mã') in cac_cung_hoi_chieu(chi('Lộc Tồn')) or hoa_tai_cung('Hóa Lộc', chi('Thiên Mã'))")
R("cach_cuc", "Hỏa Tham cách",
  "Hỏa Tham cách (Hỏa quý cách): Tham Lang đắc địa (Thìn Tuất Sửu Mùi, Tý Ngọ) gặp Hỏa Tinh đồng cung/hội chiếu Mệnh: phát bạo, giàu nhanh, uy quyền; cổ thư: 'Tham Lang Hỏa Tinh cư miếu vượng, danh trấn chư bang'; 'Tham hỏa tương phùng' là quý cách trong Định Quý Cục.",
  {"loai": "cach_hoa_tham"},
  "Phát đạt nhanh, giàu có và uy quyền đến bất ngờ; hợp kinh doanh, đầu tư, nghề cạnh tranh.", "tài lộc",
  "Tham Lang hãm địa gặp Hỏa Tinh: phát bạo thành họa, nóng vội phá tài; gặp thêm sát tinh, Hóa Kỵ thì cách phá, dễ tai họa bất ngờ.",
  "《骨髓賦》: '貪狼火星居廟旺名鎮諸邦'; 《定貴局》: '貪火相逢'.", "da_doi_chieu", True,
  "'Tham Lang' in sao_hoi_chieu_tat_ca(la_so,'Mệnh') and 'Hỏa Tinh' in sao_hoi_chieu_tat_ca(la_so,'Mệnh') and trang_thai_sao('Tham Lang',chi('Tham Lang')) in ('mieu','vuong')")
R("cach_cuc", "Linh Tham cách",
  "Linh Tham cách: Tham Lang đắc địa gặp Linh Tinh đồng cung/hội chiếu Mệnh: tương tự Hỏa Tham nhưng phát chậm và âm ỉ hơn, cổ thư: 'Tham Linh tịnh thủ, tướng tướng chi danh'; cần Tham Lang đắc địa mới thành cách.",
  {"loai": "cach_linh_tham"},
  "Phát đạt lớn, có uy quyền; thành tựu đến sau tích lũy, bền hơn Hỏa Tham.", "tài lộc",
  "Tham Lang hãm địa gặp Linh Tinh: âm họa, trắc trở bất ngờ; gặp sát tinh Hóa Kỵ thì cách phá.",
  "《骨髓賦》: '貪鈴並守將相之名'.", "da_doi_chieu", True,
  "'Tham Lang' in sao_hoi_chieu_tat_ca(la_so,'Mệnh') and 'Linh Tinh' in sao_hoi_chieu_tat_ca(la_so,'Mệnh') and trang_thai_sao('Tham Lang',chi('Tham Lang')) in ('mieu','vuong')")
R("cach_cuc", "Mệnh Vô Chính Diệu cách",
  "Mệnh Vô Chính Diệu: cung Mệnh không có chính tinh; luận bằng sao đối cung và tam hợp; thành cách khi đối cung có chính tinh đắc địa cát (Tử Phủ, Nhật Nguyệt, Phủ Tướng) và tam hợp có cát tinh; cổ thư vừa cảnh báo 'Mệnh vô chính diệu, yểu chiết cô bần' vừa ghi các cách thành như Phủ Tướng triều viên cho Mệnh vô chủ tinh.",
  {"loai": "menh_vo_chinh_dieu"},
  "Thành bại tùy sao đối cung: đối cung mạnh cát thì thành cách, yếu hung thì trắc trở; hợp nghề linh hoạt, mượn lực bên ngoài.", "tính cách",
  "Đối cung cũng vô chính diệu hoặc sao hãm địa gặp sát tinh, Không Kiếp giáp Mệnh: cách yếu thật sự, cô độc trắc trở.",
  "《骨髓賦》: '命無正曜，夭折孤貧'; 《定貴局》: '府相朝垣' (命無主星，天府居官祿、天相居財帛).", "da_doi_chieu", True,
  "not any(s in CHINH_TINH_14 for s in sao_tai_cung(la_so,'Mệnh'))")
R("cach_cuc", "Cự Cơ Mão Dậu cách",
  "Cự Cơ Mão Dậu cách: Cự Môn và Thiên Cơ đồng cung tại Mão hoặc Dậu thủ Mệnh: cách quý về văn chương, mưu lược, cổ thư: 'Cự Cơ đồng cung, công khanh chi vị'; tại Mão là 'Cự Cơ cư Mão' trong Định Quý Cục; cần Hóa Lộc/Khoa hội chiếu để trọn cách.",
  {"loai": "cach_cu_co"},
  "Quý hiển nhờ mưu lược và ngôn ngữ; hợp chính trị, ngoại giao, giáo dục, tư vấn.", "sự nghiệp",
  "Cự Cơ Mão Dậu gặp sát tinh, Hóa Kỵ: mưu lược thành thị phi, 'Cơ Cự' tại Thân cung cổ thư chê phá cách; thiếu cát hóa thì quý giảm.",
  "《骨髓賦》: '巨機同宮公卿之位'; 《定貴局》: '巨機居卯'.", "da_doi_chieu", True,
  "chi('Cự Môn')==chi('Thiên Cơ')==chi_cua_cung('Mệnh') and CHI[chi('Cự Môn')] in ['Mão','Dậu']")
R("cach_cuc", "Nhật Lệ Trung Thiên cách",
  "Nhật Lệ Trung Thiên cách: Thái Dương thủ Mệnh tại Ngọ (miếu địa sáng nhất): cổ thư: 'Thái Dương cư Ngọ, vị chi Nhật Lệ Trung Thiên, hữu chuyên quyền chi quý, địch quốc chi phú' — quý hiển, quyền lực, giàu có.",
  {"loai": "cach_nhat_le"},
  "Quý hiển, quyền lực và danh tiếng lớn; hợp lãnh đạo, vị trí công chúng.", "sự nghiệp",
  "Thái Dương tại Ngọ gặp Hóa Kỵ (can Giáp), sát tinh xung phá: quyền quý giảm, lao tâm; sinh ban đêm thì sáng giảm một phần.",
  "《太微賦》: '太陽居午，謂之日麗中天，有專權之貴，敵國之富'; 《定富局》: '金燦光輝'.", "da_doi_chieu", True,
  "chi('Thái Dương')==chi_cua_cung('Mệnh') and CHI[chi('Thái Dương')]=='Ngọ'")
R("cach_cuc", "Nguyệt Lãng Thiên Môn cách",
  "Nguyệt Lãng Thiên Môn cách: Thái Âm thủ Mệnh tại Hợi (sáng nhất về đêm, 'Nguyệt lạc Hợi cung'): cổ thư: 'Nguyệt lãng thiên môn, tiến tước phong hầu' — phú quý, danh tiếng thanh nhã.",
  {"loai": "cach_nguyet_lang"},
  "Phú quý thanh nhã, danh tiếng tốt; hợp văn hóa, tài chính, bất động sản.", "sự nghiệp",
  "Thái Âm tại Hợi gặp Hóa Kỵ, sát tinh: phú quý giảm; sinh ban ngày thì sáng giảm, cần cát tinh bù.",
  "《骨髓賦》: '月朗天門進爵封侯'; 《定貴局》: '月落亥宮'.", "da_doi_chieu", True,
  "chi('Thái Âm')==chi_cua_cung('Mệnh') and CHI[chi('Thái Âm')]=='Hợi'")
R("cach_cuc", "Thạch Trung Ẩn Ngọc cách",
  "Thạch Trung Ẩn Ngọc cách: Cự Môn thủ Mệnh tại Tý hoặc Ngọ: ngọc ẩn trong đá — tài năng kín đáo, phát muộn mà quý, cổ thư: 'Tử Ngọ Cự Môn, Thạch trung ẩn ngọc'; cần Hóa Lộc/Khoa, cát tinh hội chiếu để ngọc lộ ra.",
  {"loai": "cach_thach_trung"},
  "Tài năng kín đáo, phát muộn mà bền quý; hợp nghiên cứu, giáo dục, nghề chuyên môn sâu.", "sự nghiệp",
  "Cự Môn Tý Ngọ gặp Hóa Kỵ, sát tinh: ngọc không lộ, thị phi che tài; thiếu cát hóa thì chỉ là tiềm năng chưa phát.",
  "《骨髓賦》: '子午巨門石中隱玉'; 《補遺骨髓賦》: '石中隱玉格'.", "da_doi_chieu", True,
  "chi('Cự Môn')==chi_cua_cung('Mệnh') and CHI[chi('Cự Môn')] in ['Tý','Ngọ']")
R("cach_cuc", "Phủ Tướng Triều Viên cách",
  "Phủ Tướng Triều Viên cách: Thiên Phủ và Thiên Tướng hội chiếu Mệnh (điển hình: Mệnh vô chính diệu, Phủ cư Quan Lộc, Tướng cư Tài Bạch triều về Mệnh): cổ thư: 'Phủ Tướng đồng lai hội Mệnh cung, toàn gia thực lộc'.",
  {"loai": "cach_phu_tuong"},
  "Phú quý, gia đình sung túc, sự nghiệp và tài sản đều vững; hợp quản lý, tài chính.", "sự nghiệp",
  "Phủ Tướng gặp Không Kiếp, sát tinh xung phá: kho trống ấn hư, cách phá; Tướng bị giáp Kình Đà/Liêm Trinh thì giảm quý.",
  "《骨髓賦》: '府相同來會命宮全家食祿'; 《定貴局》: '府相朝垣'.", "da_doi_chieu", True,
  "set(['Thiên Phủ','Thiên Tướng']) <= set(sao_hoi_chieu_tat_ca(la_so,'Mệnh'))")
R("cach_cuc", "Thất Sát Triều Đẩu cách",
  "Thất Sát Triều Đẩu cách: Thất Sát thủ Mệnh tại Dần Thân Tý Ngọ, đối cung có Tử Vi (Thất Sát triều về Tử Vi - Bắc Đẩu): cổ thư: 'Thất Sát triều đẩu, tước lộc vinh xương'; cần cát tinh hội chiếu để trọn cách.",
  {"loai": "cach_that_sat_trieu_dau"},
  "Tước lộc vinh hiển, uy quyền lớn; hợp quân sự, lãnh đạo, quản trị cấp cao.", "sự nghiệp",
  "Thất Sát hãm địa gặp sát tinh, đối cung Tử Vi yếu hoặc gặp Không Kiếp: cách phá, uy quyền thành hình thương.",
  "《骨髓賦》: '七殺朝鬥爵祿榮昌'; 《定貴局》: '七殺朝鬥'.", "da_doi_chieu", True,
  "chi('Thất Sát')==chi_cua_cung('Mệnh') and CHI[chi('Thất Sát')] in ['Dần','Thân','Tý','Ngọ'] and chi('Tử Vi')==(chi('Thất Sát')+6)%12")
R("cach_cuc", "Nhật Nguyệt Tịnh Minh cách",
  "Nhật Nguyệt Tịnh Minh cách: Thái Dương và Thái Âm đều đắc địa hội chiếu Mệnh (Dương tại Dần–Ngọ, Âm tại Dậu–Sửu): cổ thư: 'Nhật Nguyệt tịnh minh, tá cửu trùng ư Nghiêu điện'; danh tài song toàn.",
  {"loai": "cach_nhat_nguyet_tinh_minh"},
  "Danh vị và tài lộc song toàn, quý phú đều có; hợp vị trí công chúng và quản lý tài chính.", "sự nghiệp",
  "Một trong hai sao hãm địa hoặc hóa Kỵ: tịnh minh thành bán cách; cả hai hãm địa là phản bối, cách phá hoàn toàn.",
  "《骨髓賦》: '日月並明佐九重於堯殿'; 《定貴局》: '日月並明'.", "da_doi_chieu", True,
  "trang_thai_sao('Thái Dương',chi('Thái Dương')) in ('mieu','vuong') and trang_thai_sao('Thái Âm',chi('Thái Âm')) in ('mieu','vuong')")
R("cach_cuc", "Minh Châu Xuất Hải cách",
  "Minh Châu Xuất Hải cách: Mệnh tại Mùi vô chính diệu, Thái Dương tại Mão, Thái Âm tại Hợi cùng hội chiếu: ngọc minh châu ra biển, quý hiển thanh nhã; cổ thư Định Quý Cục ghi rõ cấu trúc này.",
  {"loai": "cach_minh_chau"},
  "Quý hiển thanh nhã, danh tiếng và tài lộc đều tốt; hợp văn hóa, giáo dục, vị trí thanh quý.", "sự nghiệp",
  "Mệnh Mùi gặp sát tinh, Nhật Nguyệt bị Hóa Kỵ xung phá: minh châu bị che, cách phá; Mệnh Mùi có chính tinh khác thì không phải cách này.",
  "《定貴局》: '明珠出海' định nghĩa Mệnh tại Mùi, Dương tại Mão, Âm tại Hợi.", "da_doi_chieu", True,
  "CHI[chi_cua_cung('Mệnh')]=='Mùi' and CHI[chi('Thái Dương')]=='Mão' and CHI[chi('Thái Âm')]=='Hợi'")

# ===================== NHÓM cung (12 luật) =====================
_CUNG = [
    ("Cung Mệnh", "Mệnh", "tính cách",
     "Cung Mệnh (命宮) chủ bản thân, tính cách, tướng mạo, hướng đi cuộc đời và nền tảng phú quý thọ yểu; là cung gốc để luận toàn lá số, cổ thư: 'Lập mệnh khả tri quý tiện, an thân tiện hiểu căn cơ'. Chính tinh thủ Mệnh định tính cách cốt lõi, tam phương tứ chính định mức thành tựu.",
     "Tính cách và nền tảng cuộc đời do chính tinh Mệnh + tam phương tứ chính quyết định.",
     "Mệnh vô chính diệu mà đối cung yếu, Mệnh gặp sát tinh Hóa Kỵ nặng: nền tảng trắc trở, cần xem Thân cung và đại hạn cứu giải.",
     "《骨髓賦》: '立命可知貴賤，安身便曉根基'; Toàn Thư quyển hai 〈一 命宮〉.", "da_doi_chieu"),
    ("Cung Huynh Đệ", "Huynh Đệ", "tính cách",
     "Cung Huynh Đệ (兄弟) chủ anh chị em, bạn bè thân thiết, đồng nghiệp ngang hàng và khả năng hợp tác; cát tinh hội chiếu thì anh em hòa thuận, có trợ lực; sát tinh, Hóa Kỵ thì anh em bất hòa, tranh chấp.",
     "Quan hệ anh em, bạn bè và hợp tác ngang hàng tốt xấu theo cát sát hội chiếu cung này.",
     "Huynh Đệ gặp Cự Môn hãm, sát tinh Hóa Kỵ: anh em thị phi, tranh chấp tài sản; cổ thư: 'Cự đáo nhị cung, tất thị huynh đệ vô nghĩa' khi Cự Môn hãm tại Huynh Đệ.",
     "《鬥數發微論》: '巨到二宮，必是兄弟無義'; Toàn Thư quyển hai 〈二兄弟〉.", "da_doi_chieu"),
    ("Cung Phu Thê", "Phu Thê", "hôn nhân",
     "Cung Phu Thê (夫妻) chủ hôn nhân, vợ/chồng, tình cảm đôi lứa; cát tinh (Thái Âm, Thiên Đồng, Thiên Tướng, Hóa Lộc/Khoa) hội chiếu thì hôn nhân hòa thuận; sát tinh, Hóa Kỵ, đào hoa tinh hãm địa thì tình cảm trắc trở, dễ ly hợp.",
     "Hôn nhân hòa thuận hay trắc trở theo sao thủ Phu Thê và tam phương tứ chính của nó; đối cung Quan Lộc cũng ảnh hưởng (sự nghiệp - hôn nhân tương hỗ).",
     "Phu Thê gặp Thất Sát, Phá Quân hãm, Hóa Kỵ, Không Kiếp: hôn nhân trắc trở, dễ chia ly; cổ thư: 'Sát lâm tam vị, định nhiên thê tử bất hòa'.",
     "《鬥數發微論》: '殺臨三位，定然妻子不和'; Toàn Thư quyển hai 〈三妻妾〉.", "da_doi_chieu"),
    ("Cung Tử Tức", "Tử Tức", "hôn nhân",
     "Cung Tử Tức (子女) chủ con cái, hậu duệ, học trò, cấp dưới và khả năng sinh sản, sáng tạo; cát tinh hội chiếu thì con cái hiếu thuận, có thành tựu; sát tinh, Hóa Kỵ thì con cái trắc trở, khó nuôi hoặc bất hòa.",
     "Con cái và hậu duệ tốt xấu theo cát sát cung Tử Tức; cũng phản ánh khả năng đào tạo, dẫn dắt người khác.",
     "Tử Tức gặp Kình Dương, sát tinh, Hóa Kỵ: cổ thư: 'Hình sát thủ tử cung, tử nan phụng lão'; gặp Không Kiếp thì duyên con mỏng.",
     "《鬥數發微論》: '刑殺守子宮，子難奉老'; Toàn Thư quyển hai 〈四子女〉.", "da_doi_chieu"),
    ("Cung Tài Bạch", "Tài Bạch", "tài lộc",
     "Cung Tài Bạch (財帛) chủ tiền tài, cách kiếm tiền, quản lý tài chính và nguồn thu; Vũ Khúc, Thiên Phủ, Thái Âm đắc địa, Hóa Lộc, Lộc Tồn hội chiếu thì giàu có; Không Kiếp, Hóa Kỵ, sát tinh thì hao tài, tụ tán thất thường.",
     "Khả năng kiếm tiền và giữ tiền theo sao Tài Bạch + tam phương (Mệnh, Quan Lộc, Phúc Đức hội chiếu Tài).",
     "Tài Bạch gặp Địa Không Địa Kiếp, Hóa Kỵ xung chiếu: 'Chư hung chiếu tài bạch, tụ tán vô thường' — tài đến rồi đi.",
     "《鬥數發微論》: '諸兇照財帛，聚散無常'; Toàn Thư quyển hai 〈五財帛〉.", "da_doi_chieu"),
    ("Cung Tật Ách", "Tật Ách", "sức khỏe",
     "Cung Tật Ách (疾厄) chủ sức khỏe, bệnh tật, tai nạn và thể chất; Thiên Lương, Hóa Khoa hội chiếu thì bệnh nhẹ dễ giải; sát tinh, Hóa Kỵ, Cự Môn ám tinh thì bệnh tật, tai nạn cần chú ý; bệnh cụ thể theo tính chất sao thủ Tật Ách.",
     "Sức khỏe và nguy cơ bệnh tật theo cát sát Tật Ách; nên dùng để nhắc khám sức khỏe, không thay thế chẩn đoán y khoa.",
     "Tật Ách gặp Kình Đà Hỏa Linh, Hóa Kỵ nặng: bệnh nặng, tai nạn; cổ thư: 'Dương Đà thủ tật ách, nhãn mục hôn manh' là lời cổ theo sao cụ thể.",
     "《鬥數發微論》: '羊陀守疾厄，眼目昏肓'; Toàn Thư quyển hai 〈六疾厄〉.", "da_doi_chieu"),
    ("Cung Thiên Di", "Thiên Di", "sự nghiệp",
     "Cung Thiên Di (遷移) chủ ra ngoài, di chuyển, môi trường bên ngoài, quan hệ xã hội và đối tác; là cung đối của Mệnh nên ảnh hưởng trực tiếp tới Mệnh; cát tinh hội chiếu thì ra ngoài gặp quý nhân, sát tinh thì tai nạn di chuyển, thị phi bên ngoài.",
     "Vận ra ngoài, di chuyển và quan hệ xã hội tốt xấu theo sao Thiên Di; Thiên Di mạnh cát thì hợp lập nghiệp xa nhà.",
     "Thiên Di gặp sát tinh, Hóa Kỵ xung chiếu Mệnh: trắc trở bên ngoài, tai nạn di chuyển; cổ thư: 'Hỏa Linh đáo thiên di, trường đồ tịch mịch'.",
     "《鬥數發微論》: '火鈴到遷移，長途寂寞'; Toàn Thư quyển hai 〈七遷移〉.", "da_doi_chieu"),
    ("Cung Nô Bộc", "Nô Bộc", "sự nghiệp",
     "Cung Nô Bộc (奴僕, nay gọi Giao Hữu) chủ bạn bè, cấp dưới, nhân viên, đối tác cấp dưới và người giúp việc; cát tinh hội chiếu thì có trợ lực từ cấp dưới; sát tinh thì cấp dưới phản trắc, khó quản; cổ thư: 'Ác tinh ứng bát cung, nô bộc hữu trợ' — sát tinh tại Nô Bộc đôi khi lại hợp quản người cứng rắn.",
     "Quan hệ cấp dưới, bạn bè và khả năng dùng người theo cát sát cung Nô Bộc.",
     "Nô Bộc gặp Hóa Kỵ, sát tinh nặng: cấp dưới bất hòa, bị phản; Lộc Tồn tại Nô Bộc cổ thư chê 'Lộc cư nô bộc túng hữu quan dã bôn trì'.",
     "《太微賦》: '祿居奴仆縱有官也奔馳'; Toàn Thư quyển hai 〈八奴僕〉.", "da_doi_chieu"),
    ("Cung Quan Lộc", "Quan Lộc", "sự nghiệp",
     "Cung Quan Lộc (官祿) chủ sự nghiệp, nghề nghiệp, địa vị công danh; Tử Vi, Thiên Phủ, Thái Dương đắc địa, Hóa Quyền/Khoa/Lộc hội chiếu thì công danh hiển đạt; sát tinh Hóa Kỵ thì sự nghiệp trắc trở, thị phi công việc.",
     "Sự nghiệp và công danh theo sao Quan Lộc + tam phương (Mệnh, Tài Bạch hội chiếu Quan).",
     "Quan Lộc gặp Liêm Trinh sát tinh: cổ thư: 'Hình sát đồng Liêm Trinh ư quan lộc, gia nữu nan đào' — vướng pháp lý công việc; gặp Không Kiếp thì sự nghiệp hư hao.",
     "《太微賦》: '刑殺同廉貞於官祿，枷扭難逃'; Toàn Thư quyển hai 〈九官祿〉.", "da_doi_chieu"),
    ("Cung Điền Trạch", "Điền Trạch", "tài lộc",
     "Cung Điền Trạch (田宅) chủ nhà cửa, bất động sản, tài sản cố định và môi trường sống gia đình; Thiên Phủ, Thái Âm, Lộc Tồn, Hóa Lộc hội chiếu thì nhà đất dồi dào; Phá Quân, Không Kiếp thì nhà đất biến động, 'tiên phá hậu thành'.",
     "Nhà đất và tài sản cố định theo cát sát Điền Trạch; hợp tích sản bất động sản khi cát tinh hội chiếu.",
     "Điền Trạch gặp Phá Quân hãm, Không Kiếp: nhà đất hao tán, chuyển nhà nhiều; cổ thư: 'Điền trạch ngộ Phá Quân, tiên phá hậu thành'.",
     "《鬥數發微論》: '田宅遇破軍，先破後成'; Toàn Thư quyển hai 〈十田宅〉.", "da_doi_chieu"),
    ("Cung Phúc Đức", "Phúc Đức", "thọ",
     "Cung Phúc Đức (福德) chủ phúc khí, hưởng thụ tinh thần, thọ yểu và phúc phần tổ tiên; cổ thư xếp Phúc Đức là cung xem đầu tiên sau Mệnh: 'Đệ nhất tiên khán Phúc Đức'; Thiên Đồng, Thiên Lương, Thái Âm đắc địa hội chiếu thì phúc thọ song toàn; Không Kiếp sát tinh thì phúc mỏng, bôn ba.",
     "Phúc khí, thọ và chất lượng đời sống tinh thần theo cát sát Phúc Đức; Phúc Đức mạnh thì cứu giải được nhiều hung của Mệnh.",
     "Phúc Đức gặp Không Kiếp: 'Phúc Đức ngộ Không Kiếp, bôn tẩu vô lực'; gặp sát tinh Hóa Kỵ nặng thì phúc thọ giảm.",
     "《骨髓賦》: '第一先看福德，再三細考遷移'; 《鬥數發微論》: '福德遇空劫，奔走無力'.", "da_doi_chieu"),
    ("Cung Phụ Mẫu", "Phụ Mẫu", "tính cách",
     "Cung Phụ Mẫu (父母) chủ cha mẹ, trưởng bối, cấp trên và giấy tờ văn thư (tương thông cung văn thư); Thái Dương chủ cha, Thái Âm chủ mẹ; cát tinh hội chiếu thì cha mẹ phúc hậu, được trưởng bối trợ giúp; sát tinh Hóa Kỵ thì khắc cha mẹ, thị phi với cấp trên, trắc trở văn thư.",
     "Quan hệ cha mẹ, trưởng bối, cấp trên và văn thư theo cát sát Phụ Mẫu; Nhật Nguyệt đắc địa thì cha mẹ phúc thọ.",
     "Phụ Mẫu gặp sát tinh, Hóa Kỵ: cổ thư: 'Hung tinh hội ư phụ mẫu thiên di, hình thương phá tổ'; Xương Khúc hóa Kỵ tại Phụ Mẫu thì văn thư trắc trở.",
     "《太微賦》: '兇星會於父母遷移，刑傷破祖'; Toàn Thư quyển hai 〈十二父母〉.", "da_doi_chieu"),
]
for ten, cung, lv, phat, ket, pha, nguon, tc in _CUNG:
    R("cung", ten, phat,
      {"loai": "cung_y_nghia", "cung": cung},
      ket, lv, pha, nguon, tc, True,
      f"sao_tai_cung(la_so, '{cung}') + sao_hoi_chieu(la_so, '{cung}')")

# ===================== NHÓM han (10 luật) =====================
R("han", "Khởi đại hạn theo cục và âm dương nam nữ",
  "Đại hạn khởi tại cung Mệnh, mỗi hạn 10 năm, tuổi khởi bằng số cục (Thủy nhị cục từ 2 tuổi, Mộc tam cục từ 3 tuổi, Kim tứ cục từ 4, Thổ ngũ cục từ 5, Hỏa lục cục từ 6, tính tuổi mụ); Dương Nam và Âm Nữ đi thuận, Âm Nam và Dương Nữ đi nghịch; can của cung đại hạn cho Tứ Hóa đại hạn.",
  {"loai": "dai_han_khoi"},
  "Xác định được cung đại hạn và khoảng tuổi của từng hạn 10 năm; luận hạn phải kết hợp sao bản mệnh tại cung hạn và Tứ Hóa đại hạn.", "sự nghiệp",
  "Tính sai hướng thuận nghịch (nhầm âm dương can năm hoặc giới tính) hoặc sai cục: toàn bộ chuỗi đại hạn lệch; đây là lỗi kỹ thuật, phải kiểm bằng code.",
  "Toàn Thư quyển hai 〈安大限訣〉, 〈定金木水火土局〉.", "da_doi_chieu", True,
  "dai_han(menh_chi, cuc, can_nam, gioi_tinh)")
R("han", "Đại hạn gặp Hóa Lộc/Tứ Hóa đại hạn",
  "Luận đại hạn: lấy can của cung đại hạn tra bảng Tứ Hóa được Tứ Hóa đại hạn; Hóa Lộc đại hạn nhập cung hạn hoặc tam phương của hạn thì 10 năm đó tài phúc thuận lợi; Hóa Quyền/Khoa đại hạn tương tự tăng quyền/danh trong hạn.",
  {"loai": "dai_han_hoa"},
  "Đại hạn có Lộc Quyền Khoa hội chiếu thì thập niên đó phát đạt về tài, quyền, danh tương ứng.", "tài lộc",
  "Tứ Hóa đại hạn gặp Hóa Kỵ đại hạn xung chiếu, sát tinh bản mệnh tại cung hạn: phát đạt giảm, trắc trở tăng; phải xem cả sao lưu niên cùng năm.",
  "Toàn Thư quyển ba 〈論大限十年禍福何如〉; bảng Tứ Hóa 〈安祿權科忌四星變化訣〉.", "da_doi_chieu", True,
  "tu_hoa_theo_can(can_cung(can_nam, cung_dai_han))")
R("han", "Đại hạn gặp Hóa Kỵ/sát tinh",
  "Đại hạn cung có sát tinh bản mệnh (Kình Đà Hỏa Linh Không Kiếp) và Hóa Kỵ (bản mệnh hoặc đại hạn) hội chiếu: thập niên trắc trở, cần thận trọng sức khỏe, tài chính, pháp lý; cổ thư: 'Dương Đà Thất Sát hạn vận mạc phùng, phùng chi định hữu hình thương'.",
  {"loai": "dai_han_sat"},
  "Thập niên hạn đó nhiều trắc trở; mức độ tùy chính tinh cung hạn đắc địa hay hãm địa và cát tinh cứu giải.", "sự nghiệp",
  "Cung hạn có chính tinh đắc địa, Hóa Khoa/Lộc đại hạn hội chiếu: trắc trở giảm rõ; sát tinh đắc địa được chế hóa thì thành thử thách có ích.",
  "《鬥數發微論》: '羊陀七殺限運莫逢，逢之定有刑傷'.", "da_doi_chieu", True,
  "sao_tai_cung_han + tu_hoa_dai_han['Hóa Kỵ']")
R("han", "Tiểu hạn khởi theo tam hợp năm sinh",
  "Tiểu hạn khởi cung theo tam hợp địa chi năm sinh: Dần Ngọ Tuất khởi Thìn, Thân Tý Thìn khởi Tuất, Tỵ Dậu Sửu khởi Mùi, Hợi Mão Mùi khởi Sửu; nam đi thuận, nữ đi nghịch, mỗi tuổi một cung; tiểu hạn xem cùng lưu niên để định cát hung năm đó.",
  {"loai": "tieu_han"},
  "Xác định cung tiểu hạn từng tuổi; luận năm phải kết hợp tiểu hạn + lưu niên + đại hạn (tam hạn).", "sự nghiệp",
  "Nhầm cung khởi theo tam hợp năm sinh hoặc nhầm hướng nam nữ: tiểu hạn lệch toàn bộ; phải kiểm bằng code.",
  "Toàn Thư quyển hai 〈安小限訣〉.", "da_doi_chieu", True,
  "tieu_han(chi_nam, gioi_tinh, tuoi_mu)")
R("han", "Lưu niên Thái Tuế",
  "Lưu niên: cung lưu niên là cung trùng địa chi của năm lưu niên (Thái Tuế nhập cung đó); sao bản mệnh tại cung lưu niên và Tứ Hóa lưu niên (theo can năm lưu niên) định cát hung năm đó; cổ thư có thiên riêng luận lưu niên Thái Tuế cát hung tinh sát.",
  {"loai": "luu_nien"},
  "Năm lưu niên cát hung theo sao tại cung Thái Tuế + Tứ Hóa lưu niên + quan hệ với đại hạn, tiểu hạn.", "sự nghiệp",
  "Chỉ xem lưu niên mà bỏ đại hạn/tiểu hạn: kết luận năm thiếu căn cứ; Thái Tuế nhập cung có sát tinh nặng mà đại hạn đang tốt thì hung giảm.",
  "Toàn Thư quyển ba 〈論流年太歲吉凶星殺〉, 〈論二限太歲吉凶〉.", "da_doi_chieu", True,
  "luu_nien_cung(chi_nam_luu); tu_hoa_theo_can(can_nam_luu)")
R("han", "Lưu Lộc lưu Kỵ và sao lưu",
  "Sao lưu niên: Lưu Lộc Tồn, Lưu Kình Dương, Lưu Đà La theo can năm lưu niên (cùng bảng Lộc Tồn/Kình Đà bản mệnh); Lưu Hóa Lộc/Kỵ theo can lưu niên; lưu Lộc nhập cung hạn thì năm đó tài phúc, lưu Kỵ nhập/xung cung hạn thì năm đó trắc trở ở phương diện cung đó.",
  {"loai": "luu_sao"},
  "Năm có lưu Lộc hội hạn: tài phúc thuận; lưu Kỵ nhập/xung hạn: trắc trở, cần thận trọng phương diện cung bị Kỵ.", "tài lộc",
  "Lưu Lộc gặp Không Kiếp bản mệnh tại cung lưu: lộc bị phá; lưu Kỵ mà đại hạn đang cát mạnh: hung giảm, chỉ là trắc trở nhỏ.",
  "Toàn Thư quyển hai 〈安流祿流羊流陀訣〉.", "da_doi_chieu", True,
  "LOC_TON[can_luu], (loc+1)%12, (loc-1)%12; tu_hoa_theo_can(can_luu)")
R("han", "Tam hạn tương hợp (đại hạn, tiểu hạn, lưu niên)",
  "Luận hạn phải hợp ba lớp: đại hạn (10 năm) định nền, tiểu hạn và lưu niên (1 năm) định ứng kỳ; cổ thư: 'Nhị hạn tương nhân, cát hung đồng đoạn'; năm mà cả ba lớp cùng cát thì phát lớn, cùng hung thì họa nặng, lệch nhau thì cát hung bù trừ.",
  {"loai": "tam_han"},
  "Ứng kỳ năm cụ thể chỉ kết luận khi đại hạn, tiểu hạn, lưu niên cùng chỉ một hướng; lệch hướng thì kết luận giảm mức.", "sự nghiệp",
  "Chỉ một lớp hạn cát/hung mà kết luận tuyệt đối cho năm đó: sai phương pháp; phải ghi rõ lớp nào cát lớp nào hung.",
  "《增補太微賦》: '二限相因，吉兇同斷'.", "da_doi_chieu", False,
  "# Tổng hợp ba lớp: dai_han + tieu_han + luu_nien; cần đánh giá định tính từng lớp")
R("han", "Hạn gặp Không Kiếp",
  "Đại hạn/lưu niên đi tới cung có Địa Không Địa Kiếp bản mệnh: giai đoạn hư hao, phá tài, biến động bất ngờ; cổ thư: 'Hạng Vũ anh hùng, hạn chí Thiên Không nhi táng quốc; Thạch Sùng hào phú, hạn hành Kiếp địa dĩ vong gia' — lời cổ thư nhấn mạnh hạn Không Kiếp là trọng điểm trắc trở, mức độ tùy cát tinh cứu giải.",
  {"loai": "han_khong_kiep"},
  "Giai đoạn hạn Không Kiếp: tài lộc và sự nghiệp dễ hư hao, cần phòng thủ, tránh đầu tư mạo hiểm.", "sự nghiệp",
  "Cung hạn Không Kiếp có chính tinh đắc địa hóa Lộc/Quyền, cát tinh hội chiếu: hao giảm, có thể thành chuyển hướng nghề nghiệp tốt; Không Kiếp tại Mão Dậu có cát tinh thì nhẹ hơn.",
  "《骨髓賦》: '項羽英雄限至天空而喪國，石崇豪富限行劫地以亡家'.", "da_doi_chieu", True,
  "chi('Địa Không')==cung_han or chi('Địa Kiếp')==cung_han")
R("han", "Hạn tốt xấu theo mệnh thân hạn tương hỗ",
  "Nguyên tắc tổng luận hạn: mệnh tốt, thân tốt, hạn tốt thì đến già vinh xương; mệnh suy, thân suy, hạn suy thì trắc trở cả đời; mệnh tốt mà hạn xấu thì giai đoạn đó khó khăn nhưng nền tảng cứu được; cổ thư: 'Mệnh hảo thân hảo hạn hảo đáo lão vinh xương'.",
  {"loai": "menh_than_han"},
  "Kết luận hạn phải đặt trong tương quan mệnh - thân - hạn; không luận hạn tách rời nền mệnh.", "sự nghiệp",
  "Luận một đại hạn hung mà bỏ qua mệnh thân mạnh cát: kết luận quá nặng; ngược lại mệnh yếu mà hạn cát cũng không thành đại phát.",
  "《骨髓賦》: '命好身好限好到老榮昌。命衰身衰限衰終身乞丐'.", "da_doi_chieu", False,
  "# Nguyên tắc tổng hợp định tính: đánh giá mệnh, thân, hạn riêng rồi kết hợp")
R("han", "Thái Tuế và vòng sao hạn",
  "Vòng Thái Tuế 12 sao hạn (Thái Tuế, Thiếu Dương, Tang Môn, Thiếu Âm, Quan Phù, Tử Phù, Tuế Phá, Long Đức, Bạch Hổ, Phúc Đức, Điếu Khách, Trực Phù) an theo địa chi năm lưu niên: Thái Tuế tại cung năm đó, các sao còn lại thuận hành; Tang Môn, Bạch Hổ, Quan Phù, Điếu Khách là sao hung của năm, Long Đức Phúc Đức là sao cát giải; cổ thư luận lưu niên Thái Tuế cát hung tinh sát và 'Dương Đà bằng Thái Tuế dĩ dẫn hành'.",
  {"loai": "thai_tue"},
  "Sao hạn Thái Tuế bổ sung luận năm: cung có Tang Môn/Bạch Hổ/Quan Phù lưu niên thì phương diện đó cần thận trọng; Long Đức/Phúc Đức lưu niên thì có giải cứu.", "sự nghiệp",
  "Vòng Thái Tuế là lớp phụ: chỉ dùng sao hạn mà bỏ sao bản mệnh và Tứ Hóa lưu niên thì kết luận lệch; sao hạn hung mà cung đó bản mệnh cát mạnh thì hung giảm.",
  "Toàn Thư quyển ba 〈論流年太歲吉凶星殺〉; 《太微賦》: '羊陀憑太歲以引行，病符官符皆作禍'.", "da_doi_chieu", True,
  "thai_tue = chi_nam_luu; vong = [(thai_tue+i)%12 for i in range(12)]")


def gan_id():
    for i, r in enumerate(RULES, start=1):
        r2 = {"id": f"TV{i:03d}"}
        r2.update(r)
        RULES[i - 1] = r2


TRUONG_BAT_BUOC = ["id", "nhom", "ten", "phat_bieu", "dieu_kien", "ket_luan",
                   "linh_vuc", "dieu_kien_pha", "nguon", "do_tin_cay_nguon",
                   "kiem_dinh_duoc_bang_code", "ma_gia_code"]
NHOM_HOP_LE = {"chinh_tinh", "phu_tinh", "tu_hoa", "tam_phuong", "cach_cuc", "cung", "han"}
LINH_VUC_HOP_LE = {"tài lộc", "sự nghiệp", "hôn nhân", "sức khỏe", "thọ", "tính cách"}


def kiem_schema(rules):
    loi = []
    ids = set()
    for r in rules:
        for truong in TRUONG_BAT_BUOC:
            if truong not in r:
                loi.append(f"{r.get('id', '?')}: thiếu trường {truong}")
        if r["id"] in ids:
            loi.append(f"Trùng id {r['id']}")
        ids.add(r["id"])
        if r["nhom"] not in NHOM_HOP_LE:
            loi.append(f"{r['id']}: nhóm không hợp lệ {r['nhom']}")
        if r["linh_vuc"] not in LINH_VUC_HOP_LE:
            loi.append(f"{r['id']}: lĩnh vực không hợp lệ {r['linh_vuc']}")
        if r["do_tin_cay_nguon"] not in ("da_doi_chieu", "dien_giai"):
            loi.append(f"{r['id']}: do_tin_cay_nguon không hợp lệ")
        if not isinstance(r["kiem_dinh_duoc_bang_code"], bool):
            loi.append(f"{r['id']}: kiem_dinh_duoc_bang_code phải là bool")
        if not r["phat_bieu"] or not r["ket_luan"] or not r["dieu_kien_pha"]:
            loi.append(f"{r['id']}: phát biểu/kết luận/điều kiện phá rỗng")
    return loi


def main():
    gan_id()
    loi = kiem_schema(RULES)
    if loi:
        print("LỖI SCHEMA:")
        for x in loi:
            print(" -", x)
        raise SystemExit(1)

    theo_nhom = Counter(r["nhom"] for r in RULES)
    theo_nguon = Counter(r["do_tin_cay_nguon"] for r in RULES)
    theo_lv = Counter(r["linh_vuc"] for r in RULES)
    so_code = sum(1 for r in RULES if r["kiem_dinh_duoc_bang_code"])

    du_lieu = {
        "schema": "tuvi-rules/1",
        "job_id": "J0171",
        "tong_so_luat": len(RULES),
        "thong_ke": {
            "theo_nhom": dict(sorted(theo_nhom.items())),
            "theo_do_tin_cay_nguon": dict(sorted(theo_nguon.items())),
            "theo_linh_vuc": dict(sorted(theo_lv.items())),
            "kiem_dinh_duoc_bang_code": so_code,
            "khong_kiem_dinh_duoc_bang_code": len(RULES) - so_code,
        },
        "rules": RULES,
    }
    (BASE / "rules.json").write_text(
        json.dumps(du_lieu, ensure_ascii=False, indent=2), encoding="utf-8")

    with open(BASE / "BANG_TU_HOA.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["can_nam", "can_han", "hoa_loc", "hoa_quyen", "hoa_khoa", "hoa_ky",
                    "khau_quyet", "nguon", "ghi_chu_bien_the"])
        khau_quyet = {
            "Giáp": "甲廉破武陽", "Ất": "乙機梁紫陰", "Bính": "丙同機昌廉",
            "Đinh": "丁陰同機巨", "Mậu": "戊貪陰弼機", "Kỷ": "己武貪梁曲",
            "Canh": "庚陽武陰同", "Tân": "辛巨陽曲昌", "Nhâm": "壬梁紫府武",
            "Quý": "癸破巨陰貪",
        }
        bien_the = {b["can"]: b["bien_the"] for b in TU_HOA_BIEN_THE}
        from tuvi_core import CAN_HAN
        for i, can in enumerate(CAN):
            dong = TU_HOA[can]
            w.writerow([can, CAN_HAN[i], dong[0], dong[1], dong[2], dong[3],
                        khau_quyet[can],
                        "Toàn Thư quyển hai 〈安祿權科忌四星變化訣〉",
                        bien_the.get(can, "")])

    print(f"Tổng số luật: {len(RULES)}")
    print("Theo nhóm:", dict(sorted(theo_nhom.items())))
    print("Theo độ tin cậy nguồn:", dict(sorted(theo_nguon.items())))
    print("Theo lĩnh vực:", dict(sorted(theo_lv.items())))
    print(f"Kiểm định được bằng code: {so_code}/{len(RULES)}")
    for nhom, so in theo_nhom.items():
        assert so >= 6, f"Nhóm {nhom} chỉ có {so} luật (< 6)"
    assert len(RULES) >= 80, "Tổng luật < 80"
    print("Schema OK. Đã ghi rules.json và BANG_TU_HOA.csv")


if __name__ == "__main__":
    main()
