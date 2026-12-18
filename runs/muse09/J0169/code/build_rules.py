# -*- coding: utf-8 -*-
"""
Sinh rules.json, RULEBOOK.md, SUMMARY.md cho J0169 và kiểm tra schema.

Toàn bộ luật là diễn giải tiếng Việt tự viết từ giáo lý cổ điển thuộc
phạm vi công cộng (Uyên Hải Tử Bình, Tam Mệnh Thông Hội, Trích Thiên
Tủy, Tử Bình Chân Thuyên, khẩu quyết Manh Phái truyền miệng). Không có
trích dẫn nguyên văn nào trong bộ luật; trường do_tin_cay_nguon vì vậy
đều là "dien_giai". Xem NGUON.md để biết bản công khai của từng cổ thư.

Quy ước giả mã (ma_gia_code) cho luật kiem_dinh_duoc_bang_code=true:
biểu thức Python dùng các biến/hàm do apply_rules_demo.py cung cấp
(can_nam..., chi_ngay..., co_thap_than(...), xung(...), hop_chi(...),
la_kho(...), chi_luu_nien, chi_dai_van...). Luật false giữ giả mã mô tả
điều kiện cần phán đoán định tính (vượng suy tổng thể, lực hợp hóa...).
"""
from __future__ import annotations

import json
import os
from collections import Counter

NHOM_HOP_LE = {
    "the_dung", "tac_cong", "kho_mo", "che_hoa",
    "hinh_xung_hop_xuyen", "ung_ky",
}
NHOM_HIEN_THI = {
    "the_dung": "Thể – Dụng (體用)",
    "tac_cong": "Tác Công (做功)",
    "kho_mo": "Khố / Mộ (庫墓)",
    "che_hoa": "Chế / Hóa (制化)",
    "hinh_xung_hop_xuyen": "Hình / Xung / Hợp / Xuyên (刑沖合穿)",
    "ung_ky": "Ứng Kỳ (應期)",
}
TRUONG_BAT_BUOC = [
    "id", "nhom", "ten", "phat_bieu", "dieu_kien", "ket_luan",
    "dieu_kien_pha", "nguon", "do_tin_cay_nguon",
    "kiem_dinh_duoc_bang_code", "ma_gia_code",
]

YH = "Diễn giải kiến thức chung (nền cổ thư: Uyên Hải Tử Bình 《淵海子平》)"
YH_NHAT = YH + ", mục luận nhật chủ làm gốc"
TM = "Diễn giải kiến thức chung (nền cổ thư: Tam Mệnh Thông Hội 《三命通會》)"
TM2 = TM + ", quyển 2"
DT = "Diễn giải kiến thức chung (nền cổ thư: Trích Thiên Tủy 《滴天髓》)"
TP = "Diễn giải kiến thức chung (nền cổ thư: Tử Bình Chân Thuyên 《子平真詮》)"
TP_DUNG = TP + ", mục luận dụng thần"
MP = "Diễn giải khẩu quyết Manh Phái truyền miệng (phạm vi công cộng), không chép sách hiện đại"


def R(id_, nhom, ten, phat_bieu, dieu_kien, ket_luan, dieu_kien_pha,
      nguon, kiem, ma):
    return {
        "id": id_, "nhom": nhom, "ten": ten, "phat_bieu": phat_bieu,
        "dieu_kien": dieu_kien, "ket_luan": ket_luan,
        "dieu_kien_pha": dieu_kien_pha, "nguon": nguon,
        "do_tin_cay_nguon": "dien_giai",
        "kiem_dinh_duoc_bang_code": kiem, "ma_gia_code": ma,
    }


RULES = [
    # ---------------- Thể – Dụng ----------------
    R("MP001", "the_dung", "Thể gồm nhật chủ, tỷ kiếp, ấn tinh",
      "Trong Manh Phái, phía 'Thể' (體) là phần thuộc về bản thân: nhật chủ, tỷ kiên, kiếp tài và ấn tinh (chính ấn, thiên ấn) sinh trợ nhật chủ.",
      "Thập thần của một can/tàng can so với nhật chủ thuộc {tỷ kiên, kiếp tài, chính ấn, thiên ấn}.",
      "Xác định phía chủ thể đi 'làm việc' (tác công) lên Dụng; nền để luận gánh tài, gánh quan.",
      "Ấn/tỷ kiếp quá nhiều mà không có Dụng để chế/lấy thì Thể tự vượng, luật chuyển sang MP011.",
      MP, True,
      "la_the('ty_kien') and la_the('chinh_an') and not la_the('chinh_tai')"),
    R("MP002", "the_dung", "Dụng gồm tài, quan sát, thực thương",
      "Phía 'Dụng' (用) là đối tượng Thể tác động lên hoặc thu về: chính/thiên tài, chính quan/thất sát, thực thần/thương quan.",
      "Thập thần thuộc {thực thần, thương quan, chính tài, thiên tài, chính quan, thất sát}.",
      "Tài chủ tiền của/vợ (nam mệnh cổ điển), quan sát chủ quyền vị/công việc, thực thương chủ biểu đạt, tay nghề, con cái (nữ mệnh cổ điển).",
      "Dụng bị hợp trói, nhập mộ không khai, hoặc bị chế quá độ thì không thành công dụng (xem nhóm tac_cong).",
      MP, True,
      "la_dung('chinh_tai') and la_dung('that_sat') and la_dung('thuc_than')"),
    R("MP003", "the_dung", "Khách – chủ theo vị trí trụ",
      "Manh Phái chia tứ trụ thành khách vị (năm, tháng: môi trường, gia đình gốc, xã hội) và chủ vị (ngày, giờ: bản thân, gia đình nhỏ, hậu vận). Chữ ở chủ vị mới là 'của mình'; chữ ở khách vị là 'của người/môi trường' cần được chế, hợp hoặc lấy về chủ vị.",
      "Vị trí trụ ∈ {năm, tháng} là khách; ∈ {ngày, giờ} là chủ. Chi ngày (cung phu thê) và can giờ là chủ vị điển hình.",
      "Cùng một thập thần, ở chủ vị luận là sở hữu/nội tại, ở khách vị luận là ngoại cảnh phải tác công mới đắc.",
      "Một số trường phái chia khách/chủ khác (chỉ lấy ngày-giờ đối năm-tháng là cách phổ biến nhất trong khẩu quyết); khi áp dụng phải ghi rõ quy ước.",
      MP, True,
      "o_chu_thap_than('ty_kien') or o_khach_thap_than('chinh_tai')"),
    R("MP004", "the_dung", "Lộc và Nhận của nhật chủ thuộc Thể",
      "Địa chi là Lộc (祿) của nhật chủ (can lâm quan) và Nhận (刃, dương nhận) được coi là phần thân thể/lực lượng của Thể, dù tàng can của chúng có thể mang thập thần khác.",
      "Chi trong tứ trụ bằng Lộc hoặc Nhận của nhật chủ theo bảng LOC/NHAN.",
      "Lộc chủ bổng lộc, sinh kế ổn định; Nhận chủ lực mạnh, quyết liệt, cũng chủ tranh đoạt khi bị xung.",
      "Lộc/Nhận bị xung phá, hợp trói hoặc nhập mộ thì lực Thể suy giảm; Nhận bị quan sát chế thì chuyển thành tác công (MP013).",
      TM + ", quyển 3 mục luận lộc, dương nhận", True,
      "co_chi(loc_nhat_chu) or co_chi(nhan_nhat_chu)"),
    R("MP005", "the_dung", "Ấn ở chủ vị khác ấn ở khách vị",
      "Ấn tinh ở chủ vị (ngày/giờ) là sự che chở, học vấn, quyền sử dụng thuộc về mình; ấn ở khách vị (năm/tháng) là nguồn lực của gia đình/xã hội, cần được dẫn về chủ vị mới thành của mình.",
      "Chính ấn hoặc thiên ấn xuất hiện ở tàng can/can của trụ ngày, giờ (chủ) so với trụ năm, tháng (khách).",
      "Chủ vị có ấn: tự thân có chỗ dựa, dễ được nâng đỡ; khách vị có ấn mà chủ vị không: dựa vào người ngoài, dễ bị động.",
      "Ấn bị tài chế phá (MP017) hoặc ấn quá vượng át thực thương (MP016) thì ý nghĩa che chở giảm.",
      MP, True,
      "o_chu_thap_than('chinh_an') or o_chu_thap_than('thien_an')"),
    R("MP006", "the_dung", "Tỷ kiếp ở chủ vị giúp gánh tài quan",
      "Tỷ kiếp xuất hiện ở chủ vị (đặc biệt chi ngày, can/chi giờ) tăng lực Thể, giúp nhật chủ gánh được tài và quan sát ở khách vị.",
      "Số lần xuất hiện của tỷ kiên + kiếp tài (can và tàng can) từ 2 trở lên, hoặc tỷ kiếp nằm ở chủ vị.",
      "Thể đủ lực thì tài quan ở khách vị thành đối tượng tác công đắc lợi thay vì áp lực.",
      "Tỷ kiếp quá nhiều mà tài ít thì thành tranh đoạt, phân tài (MP015); tỷ kiếp bị quan sát chế mạnh thì lực bị tiêu hao.",
      MP, True,
      "dem_thap_than('ty_kien') + dem_thap_than('kiep_tai') >= 2"),
    R("MP007", "the_dung", "Tài ở khách vị cần Thể chế hoặc lấy về",
      "Tài tinh nằm ở năm/tháng (khách vị) là tiền của trong môi trường; chỉ khi Thể ở chủ vị chế được (tỷ kiếp khắc tài), hợp lấy được, hoặc thực thương sinh dẫn về, tài mới thành của mình.",
      "Chính tài/thiên tài ở khách vị và có tỷ kiếp hoặc thực thương ở chủ vị, hoặc nhật chủ hợp can tài.",
      "Luận khả năng thu tài từ xã hội, kinh doanh, quản lý tiền của người khác thành của mình.",
      "Tài khách vị bị tỷ kiếp khách vị tranh trước, hoặc Thể quá nhược không gánh nổi, thì tài đến rồi đi.",
      MP, True,
      "(o_khach_thap_than('chinh_tai') or o_khach_thap_than('thien_tai')) and (o_chu_thap_than('ty_kien') or o_chu_thap_than('kiep_tai') or o_chu_thap_than('thuc_than') or o_chu_thap_than('thuong_quan'))"),
    R("MP008", "the_dung", "Quan sát khách vị, ấn chủ vị hóa quan",
      "Quan sát ở khách vị là áp lực/quyền lực từ môi trường; ấn tinh ở chủ vị hóa quan sát thành sinh trợ cho nhật chủ (quan ấn tương sinh), biến áp lực thành địa vị.",
      "Chính quan/thất sát ở khách vị và chính ấn/thiên ấn ở chủ vị.",
      "Chủ công danh, chức vụ, được cấp trên/tổ chức nâng đỡ; hôn nhân nữ mệnh cổ điển luận chồng có địa vị.",
      "Tài tinh phá ấn làm đứt chuỗi quan-ấn-thân; ấn bị hợp trói thì hóa giải yếu.",
      TP_DUNG, True,
      "(o_khach_thap_than('chinh_quan') or o_khach_thap_than('that_sat')) and (o_chu_thap_than('chinh_an') or o_chu_thap_than('thien_an'))"),
    R("MP009", "the_dung", "Thực thương chủ vị sinh tài khách vị",
      "Thực thần/thương quan ở chủ vị là năng lực biểu đạt của bản thân; khi chúng sinh tài ở khách vị, tài năng đổi thành thu nhập từ môi trường.",
      "Thực thần/thương quan ở chủ vị và chính tài/thiên tài ở khách vị (hoặc ngược lại theo chiều sinh thực thương -> tài).",
      "Chủ tay nghề, sáng tạo, kinh doanh bằng năng lực cá nhân.",
      "Ấn chế thực thương (kiêu đoạt thực) hoặc tài bị tỷ kiếp đoạt thì chuỗi sinh đứt.",
      MP, True,
      "(o_chu_thap_than('thuc_than') or o_chu_thap_than('thuong_quan')) and (o_khach_thap_than('chinh_tai') or o_khach_thap_than('thien_tai'))"),
    R("MP010", "the_dung", "Nhật chủ thông căn",
      "Nhật chủ được coi là có gốc (thông căn) khi trong địa chi có tàng can cùng hành với nhật chủ (tỷ kiếp tàng), mạnh nhất ở chi ngày và chi tháng (lệnh).",
      "Tồn tại chi mà tàng can chứa tỷ kiên hoặc kiếp tài so với nhật chủ.",
      "Thể có nền lực thật, không chỉ dựa vào can lộ; điều kiện tiên quyết để gánh tài quan và để hợp hóa thành công.",
      "Căn bị xung phá (chi chứa căn bị lục xung) hoặc nhập mộ thì gốc lung lay; căn ở mộ địa yếu hơn căn ở lộc/vượng địa.",
      DT, True,
      "thong_can()"),
    R("MP011", "the_dung", "Thể vượng mà không có Dụng (proxy đếm)",
      "Nếu Thể (tỷ kiếp, ấn) chiếm đa số mà Dụng (tài, quan sát, thực thương) vắng mặt, mệnh cục thiếu đối tượng tác công: có lực mà không có việc để làm, cổ điển gọi là vượng mà vô dụng. Đây là bản proxy đếm số lần xuất hiện, không thay phán đoán vượng suy theo lệnh tháng.",
      "Tổng số lần xuất hiện thập thần thuộc Thể >= 6 và không có thập thần thuộc Dụng nào xuất hiện (can + tàng can).",
      "Luận tính tự lập cao nhưng khó phát về tài quan nếu vận không bổ Dụng.",
      "Đại vận/lưu niên bổ tài quan thực thương thì cục diện đổi; đếm proxy bỏ qua trọng số lệnh tháng nên chỉ dùng sàng lọc.",
      DT, True,
      "dem_the() >= 6 and dem_dung() == 0"),
    R("MP012", "the_dung", "Thể nhược Dụng vượng cần phù trợ hoặc tòng",
      "Khi nhật chủ nhược mà tài quan thực thương quá vượng, Tử Bình truyền thống luận phù ức (dụng ấn tỷ) hoặc xét tòng cách nếu Thể nhược cực và không có gốc; Manh Phái xét xem Thể còn chế/lấy được Dụng nào không.",
      "Phán đoán vượng suy tổng thể: lệnh tháng, thông căn, số lượng và vị trí của sinh trợ so với khắc tiết hao.",
      "Quyết định hướng dụng thần và khả năng tác công; sai bước này thì mọi kết luận tài quan đảo ngược.",
      "Tòng cách giả (còn một điểm gốc/ấn) mà luận tòng thật là lỗi kinh điển; cần kiểm tra gốc ẩn trong khố.",
      TP_DUNG, False,
      "danh_gia_vuong_suy(nhat_chu, chi_thang, tang_can_toan_cuc) == 'nhuoc'"),

    # ---------------- Tác Công ----------------
    R("MP013", "tac_cong", "Quan sát chế tỷ kiếp (chế công)",
      "Quan sát khắc tỷ kiếp: quyền lực/kỷ luật chế ngự lực lượng ngang hàng của Thể. Đây là một dạng tác công chế điển hình, thường luận đắc quyền hoặc quản lý được người.",
      "Có chính quan hoặc thất sát và có tỷ kiên/kiếp tài (đặc biệt Nhận) cùng xuất hiện, quan sát không bị hợp trói.",
      "Chủ quyền vị, khả năng quản lý, chế ngự cạnh tranh; Nhận được chế thì hung thành uy.",
      "Thực thương chế sát quá mạnh làm mất chế; tài sinh sát quá vượng mà Thể nhược thì chế ngược thành hại thân.",
      MP, True,
      "(co_thap_than('chinh_quan') or co_thap_than('that_sat')) and (co_thap_than('ty_kien') or co_thap_than('kiep_tai'))"),
    R("MP014", "tac_cong", "Thực thương chế sát",
      "Thực thần/thương quan khắc thất sát: dùng năng lực, mưu trí chế ngự áp lực và nguy hiểm. Cổ điển coi thực thần chế sát là cách cục tốt khi nhật chủ có gốc.",
      "Có thực thần hoặc thương quan và có thất sát; thực thương có lực (thông căn hoặc được lệnh).",
      "Chủ uy quyền bằng chuyên môn, quân đội/pháp luật/kỹ thuật; nữ mệnh cổ điển luận chế được chồng/khắc chế áp lực hôn nhân.",
      "Ấn chế thực thương (kiêu đoạt thực) phá công; sát bị hợp trói thì không cần chế, chế thành thừa.",
      YH, True,
      "(co_thap_than('thuc_than') or co_thap_than('thuong_quan')) and co_thap_than('that_sat')"),
    R("MP015", "tac_cong", "Tỷ kiếp chế tài, tranh tài phân tài",
      "Tỷ kiếp khắc tài: Thể trực tiếp chế/lấy tài. Tỷ kiếp ở chủ vị chế tài khách vị là đắc tài; tỷ kiếp nhiều mà tài ít là tranh đoạt, phân chia.",
      "Có tỷ kiên/kiếp tài và chính tài/thiên tài cùng xuất hiện.",
      "Chủ khả năng giành tiền của, cạnh tranh thương trường; cũng chủ hao tài vì bạn bè/anh em nếu tỷ kiếp ở khách vị mạnh hơn.",
      "Quan sát chế tỷ kiếp giúp giữ tài; thực thương sinh tài bổ nguồn thì tranh mà không cạn.",
      MP, True,
      "(co_thap_than('ty_kien') or co_thap_than('kiep_tai')) and (co_thap_than('chinh_tai') or co_thap_than('thien_tai'))"),
    R("MP016", "tac_cong", "Ấn chế thực thương (kiêu đoạt thực)",
      "Thiên ấn (kiêu) khắc thực thần: ấn quá vượng đoạt mất đường biểu đạt và nguồn sinh tài của thực thương, cổ điển gọi kiêu thần đoạt thực.",
      "Có thiên ấn và thực thần cùng xuất hiện, thiên ấn có lực hơn thực thần.",
      "Chủ bế tắc biểu đạt, hao nguồn thu, sức khỏe/dinh dưỡng theo luận cổ điển; cũng có thể là nghiên cứu sâu nếu thực thương chuyển hướng.",
      "Tài chế ấn giải cứu thực thần; thực thương thông căn mạnh thì không bị đoạt.",
      YH, True,
      "co_thap_than('thien_an') and co_thap_than('thuc_than')"),
    R("MP017", "tac_cong", "Tài chế ấn (tài phá ấn)",
      "Tài khắc ấn: tiền của/mục tiêu thực tế phá sự che chở và học vấn của ấn. Tài ở chủ vị chế ấn khách vị có thể là tự lập; tài phá ấn chủ vị là mất chỗ dựa.",
      "Có chính tài/thiên tài và chính ấn/thiên ấn cùng xuất hiện.",
      "Luận đánh đổi giữa tiền bạc và học vấn/chỗ dựa; ấn là dụng thần mà bị tài phá là phá cách trong Tử Bình.",
      "Quan sát thông quan tài-ấn (tài sinh quan, quan sinh ấn) hóa giải xung khắc trực tiếp.",
      TP_DUNG, True,
      "(co_thap_than('chinh_tai') or co_thap_than('thien_tai')) and (co_thap_than('chinh_an') or co_thap_than('thien_an'))"),
    R("MP018", "tac_cong", "Hợp lấy tài (nhật chủ hợp tài)",
      "Nhật chủ hợp thiên can với can tài (ví dụ Giáp hợp Kỷ chính tài) là hình tượng 'hợp lấy' tài về mình, một dạng tác công hợp điển hình của Manh Phái.",
      "Can tài (chính tài hoặc thiên tài lộ can) hợp với nhật chủ theo ngũ hợp thiên can.",
      "Chủ đắc tài, gắn bó với tiền của/vợ; tài hợp thân thường luận tài đến với mình.",
      "Can tài bị xung phá, hợp với can khác trước (tranh hợp), hoặc nhật chủ quá nhược không gánh nổi tài hợp.",
      MP, True,
      "nhat_chu_hop_thap_than('chinh_tai') or nhat_chu_hop_thap_than('thien_tai')"),
    R("MP019", "tac_cong", "Hợp giữ quan sát (nhật chủ hợp quan)",
      "Nhật chủ hợp can quan sát (ví dụ Ất hợp Canh chính quan) là hợp giữ quyền vị/áp lực về phía mình, biến khắc thành hợp.",
      "Can chính quan hoặc thất sát lộ can hợp với nhật chủ theo ngũ hợp.",
      "Chủ đắc chức vụ, gắn bó với tổ chức; nữ mệnh cổ điển luận hợp chồng.",
      "Hợp mà hóa khí bất lợi, quan bị thực thương chế phá, hoặc tranh hợp với tỷ kiếp.",
      MP, True,
      "nhat_chu_hop_thap_than('chinh_quan') or nhat_chu_hop_thap_than('that_sat')"),
    R("MP020", "tac_cong", "Xung chế: chi chủ vị xung chi khách vị",
      "Địa chi ở chủ vị (ngày/giờ) lục xung địa chi ở khách vị (năm/tháng) là tác công xung chế: Thể chủ động xung động môi trường, khai khố hoặc phá chữ khách vị.",
      "Chi ngày hoặc chi giờ lục xung chi năm hoặc chi tháng.",
      "Chủ biến động, di chuyển, mở ra cơ hội/tiền của bị đóng; xung đúng chữ tài/quan khách vị luận đắc.",
      "Xung vào Lộc/Nhận của nhật chủ hoặc cung phu thê mà không có cứu thì thành phá; xung quá nhiều thành loạn.",
      MP, True,
      "xung(chi_ngay, chi_nam) or xung(chi_ngay, chi_thang) or xung(chi_gio, chi_nam) or xung(chi_gio, chi_thang)"),
    R("MP021", "tac_cong", "Hình chế",
      "Quan hệ hình (tam hình, Tý-Mão hình, tự hình) giữa các chi là tác công hình chế: mài giũa, cọ xát, pháp lý, thương tổn tùy chữ bị hình là Thể hay Dụng.",
      "Tồn tại cặp chi có quan hệ hình, hoặc đủ bộ tam hình Dần-Tỵ-Thân / Sửu-Tuất-Mùi.",
      "Hình đúng chữ Dụng khách vị có thể là chế đắc; hình vào Thể/chủ vị luận hao tổn, kiện tụng, sức khỏe theo cổ điển.",
      "Hợp giải hình (chi bị hình được lục hợp giữ) làm giảm lực hình; hình mà không có chữ đích rõ thì chỉ là tiềm năng.",
      TM2 + " mục luận tam hình", True,
      "co_cap_hinh() or tam_hinh_du(chi_list)"),
    R("MP022", "tac_cong", "Xuyên chế (lục xuyên)",
      "Lục xuyên (lục hại) là tác công xuyên: phá ngầm, tổn hại lẫn nhau giữa hai chi, Manh Phái hay dùng để luận chữ bị xuyên mất công dụng.",
      "Tồn tại cặp chi thuộc sáu cặp xuyên: Tý-Mùi, Sửu-Ngọ, Dần-Tỵ, Mão-Thân, Thìn-Hợi, Dậu-Tuất.",
      "Chữ Dụng bị xuyên thì công dụng giảm; chữ kỵ bị xuyên lại có thể là chế đắc. Xuyên cung phu thê luận hôn nhân trắc trở theo cổ điển.",
      "Hợp hoặc xung mạnh hơn có thể lấn át xuyên; xuyên ở khách vị xa chủ vị lực yếu hơn.",
      MP, True,
      "co_cap_xuyen()"),
    R("MP023", "tac_cong", "Thực thương sinh tài thành chuỗi",
      "Thực thương sinh tài là chuỗi tác công sinh: năng lực (thực thương) tạo ra tiền của (tài). Chuỗi đầy đủ và không bị đứt là dấu hiệu phát tài bằng nghề nghiệp.",
      "Có thực thần/thương quan và chính tài/thiên tài cùng xuất hiện, thực thương không bị ấn chế mạnh.",
      "Chủ thu nhập từ chuyên môn, sáng tạo, kinh doanh; thương quan sinh tài thiên về đột phá, thực thần sinh tài thiên về ổn định.",
      "Kiêu đoạt thực, tỷ kiếp đoạt tài, hoặc tài nhập mộ không khai làm chuỗi đứt ở mắt xích cuối.",
      YH, True,
      "(co_thap_than('thuc_than') or co_thap_than('thuong_quan')) and (co_thap_than('chinh_tai') or co_thap_than('thien_tai'))"),
    R("MP024", "tac_cong", "Phá công do hợp trói chữ làm công",
      "Chữ đang làm công (chế, sinh, lấy) nếu bị lục hợp giữ chặt với chữ khác thì công bị trói, không phát huy được; đây là một dạng phá công thường gặp.",
      "Chi ngày hoặc chi tháng (vị trí làm công chính) bị lục hợp với chi kề, đồng thời tồn tại quan hệ chế/sinh cần phát huy.",
      "Luận việc đang làm bị ràng buộc, trì hoãn; vận xung phá hợp thì công mới thông.",
      "Hợp đúng chữ Dụng về chủ vị lại là hợp lấy đắc, không phải phá; phải xét chữ bị hợp là Thể hay Dụng và hợp về phía nào.",
      MP, True,
      "hop_chi(chi_ngay, chi_thang) or hop_chi(chi_thang, chi_nam)"),

    # ---------------- Khố / Mộ ----------------
    R("MP025", "kho_mo", "Thìn là thủy khố",
      "Thìn (辰) là khố/mộ của hành thủy: thủy nhập Thìn thì tàng trữ, tam hợp thủy cục Thân-Tý-Thìn lấy Thìn làm mộ địa.",
      "Chi Thìn xuất hiện trong tứ trụ.",
      "Thủy là tài/quan/thực thương/ấn tùy nhật chủ thì Thìn là kho chứa thập thần tương ứng.",
      "Thìn bị Tuất xung khai, bị Dậu hợp giữ, hoặc tự hình khi gặp Thìn khác thì trạng thái đóng/mở thay đổi.",
      TM, True, "co_chi('Thin') and kho_cua('Thin', 'thuy')"),
    R("MP026", "kho_mo", "Tuất là hỏa khố",
      "Tuất (戌) là khố/mộ của hành hỏa, mộ địa của tam hợp hỏa Dần-Ngọ-Tuất.",
      "Chi Tuất xuất hiện trong tứ trụ.",
      "Hỏa là thập thần nào thì Tuất chứa thập thần đó; hỏa khố khai thường luận bộc phát năng lượng/tiền của tùy thập thần.",
      "Tuất bị Thìn xung khai, Mão hợp giữ, Dậu xuyên, hoặc hình với Sửu/Mùi.",
      TM, True, "co_chi('Tuat') and kho_cua('Tuat', 'hoa')"),
    R("MP027", "kho_mo", "Sửu là kim khố",
      "Sửu (丑) là khố/mộ của hành kim, mộ địa của tam hợp kim Tỵ-Dậu-Sửu.",
      "Chi Sửu xuất hiện trong tứ trụ.",
      "Kim là tài/quan/thực thương/ấn tùy nhật chủ thì Sửu là kho chứa tương ứng, thường luận tích lũy chậm mà chắc.",
      "Sửu bị Mùi xung khai, Tý hợp giữ, Ngọ xuyên/hại, hình với Tuất/Mùi.",
      TM, True, "co_chi('Suu') and kho_cua('Suu', 'kim')"),
    R("MP028", "kho_mo", "Mùi là mộc khố",
      "Mùi (未) là khố/mộ của hành mộc, mộ địa của tam hợp mộc Hợi-Mão-Mùi.",
      "Chi Mùi xuất hiện trong tứ trụ.",
      "Mộc là thập thần nào thì Mùi chứa thập thần đó; mộc khố thường luận tích trữ nhân lực, đất đai, tài sản tùy thập thần.",
      "Mùi bị Sửu xung khai, Ngọ hợp giữ, Tý xuyên/hại, hình với Sửu/Tuất.",
      TM, True, "co_chi('Mui') and kho_cua('Mui', 'moc')"),
    R("MP029", "kho_mo", "Tài khố trong mệnh",
      "Khi tứ trụ có khố của hành tài (hành nhật chủ khắc), mệnh có 'kho tài': tiền của tích trữ trong khố, khai khố đúng lúc mới phát lớn theo luận Manh Phái.",
      "Tồn tại chi là khố của hành tài của nhật chủ.",
      "Chủ tiềm năng tích lũy tài sản lớn, bất động sản, kho bãi; giàu nghèo phụ thuộc khố đóng/mở và khố ở khách hay chủ vị.",
      "Khố tài ở khách vị mà Thể không chế/lấy được thì là kho của người; khố bị hợp giữ chặt không khai thì tài đóng băng.",
      MP, True, "co_kho_hanh(hanh_tai)"),
    R("MP030", "kho_mo", "Quan khố trong mệnh",
      "Khố của hành quan sát chứa quyền vị tiềm ẩn; khai quan khố thường luận thăng chức, đắc quyền, hoặc áp lực bộc phát tùy Thể có gánh được không.",
      "Tồn tại chi là khố của hành quan sát của nhật chủ.",
      "Chủ tiềm năng địa vị/quyền lực tích trữ; vận khai khố là ứng kỳ công danh.",
      "Thể nhược mà quan khố khai mạnh thành họa; quan khố bị thực thương chế phá thì quyền vị tổn.",
      MP, True, "co_kho_hanh(hanh_quan)"),
    R("MP031", "kho_mo", "Khai khố bằng xung",
      "Khố được khai khi gặp chi đối xung: Thìn-Tuất xung khai thủy/hỏa khố, Sửu-Mùi xung khai kim/mộc khố. Xung khai là cách khai khố mạnh nhất.",
      "Trong tứ trụ (hoặc vận niên) có cặp Thìn-Tuất hoặc Sửu-Mùi.",
      "Chữ trong khố xuất ra làm việc: tài khố khai luận phát tài, quan khố khai luận đắc quyền, mộ của Thể khai luận thoát bế tắc.",
      "Khố khai mà chữ trong khố là kỵ thần thì phát hung; xung khai quá mạnh (nhiều xung) thành phá kho, hao tán.",
      MP, True,
      "(co_chi('Thin') and co_chi('Tuat')) or (co_chi('Suu') and co_chi('Mui'))"),
    R("MP032", "kho_mo", "Khố đóng: có khố mà không xung khai (proxy)",
      "Có khố mà không có xung khai trong nguyên cục thì khố coi như đóng: tiềm năng tích trữ chưa phát, chờ vận niên xung/hình khai. Đây là proxy chỉ xét xung trực tiếp.",
      "Có ít nhất một chi khố và không có cặp lục xung nào trong tứ trụ.",
      "Luận tích lũy âm thầm, giàu chậm; ứng kỳ phát nằm ở vận niên khai khố (MP063).",
      "Hình khai (Sửu-Tuất-Mùi) hoặc hợp khố vẫn có thể động khố dù không xung; proxy bỏ qua hai đường này.",
      MP, True, "co_kho() and not co_cap_xung()"),
    R("MP033", "kho_mo", "Hợp khố: lục hợp giữ khố",
      "Khố bị lục hợp giữ (Thìn-Dậu, Sửu-Tý, Mùi-Ngọ, Tuất-Mão) gọi là hợp khố: khố bị trói, khó khai, hoặc được hợp về phía chữ hợp tùy vị trí khách/chủ.",
      "Tồn tại cặp lục hợp mà một bên là chi khố.",
      "Tài khố bị hợp giữ luận tiền bị đóng băng/ràng buộc; hợp khố về chủ vị có thể là giữ được kho.",
      "Vận xung phá hợp thì khố mới động; hợp mà hóa khí thành hành trong khố thì lại là bổ khố.",
      MP, True, "co_cap_hop_kho()"),
    R("MP034", "kho_mo", "Nhật chủ nhập mộ ở chi ngày/giờ",
      "Hành của nhật chủ gặp mộ địa ở chi ngày hoặc chi giờ là thân nhập mộ: lực Thể bị thu tàng, bế tắc, chờ xung khai mới phát.",
      "Chi ngày hoặc chi giờ là khố/mộ của hành nhật chủ.",
      "Luận tính thu mình, tích lũy, chậm phát; cũng luận kho chứa của bản thân nếu khố ở chủ vị và khai được.",
      "Mộ bị xung khai trong nguyên cục hoặc vận thì thoát mộ; nhật chủ tòng cách nhập mộ lại có thể là tòng đắc.",
      DT, True,
      "kho_cua(chi_ngay, hanh_nhat_chu) or kho_cua(chi_gio, hanh_nhat_chu)"),
    R("MP035", "kho_mo", "Thực thương nhập mộ, tài nhập mộ",
      "Hành thực thương hoặc hành tài nhập mộ địa của chính nó thì đường sinh tài/tiền của bị thu tàng: có nghề mà chưa ra tiền, có tài mà chưa lưu thông.",
      "Tồn tại khố của hành thực thương hoặc hành tài trong tứ trụ.",
      "Luận tiềm năng nghề nghiệp/tài sản đóng trong kho; khai mộ là ứng kỳ phát.",
      "Khố ở chủ vị và được xung khai sẵn thì không còn là bế tắc mà là kho đắc dụng.",
      MP, True,
      "co_kho_hanh(hanh_thuc_thuong) or co_kho_hanh(hanh_tai)"),
    R("MP036", "kho_mo", "Hình khai khố: Sửu-Tuất-Mùi tương hình",
      "Ba khố thổ Sửu, Tuất, Mùi tương hình lẫn nhau; hình giữa các khố có thể động/khai khố một phần, yếu và chậm hơn xung khai nhưng vẫn là đường mở kho.",
      "Ít nhất hai trong ba chi Sửu, Tuất, Mùi cùng xuất hiện (cặp hình), hoặc đủ cả ba (tam hình).",
      "Luận kho bị cọ xát mở dần, tranh chấp tài sản, đất đai; ứng kỳ khi vận bổ đủ tam hình.",
      "Hình mà khố chứa kỵ thần thì động hung; hợp giữ một khố làm giảm lực hình khai.",
      TM2 + " mục luận tam hình", True,
      "dem_trong(['Suu', 'Tuat', 'Mui']) >= 2"),

    # ---------------- Chế / Hóa ----------------
    R("MP037", "che_hoa", "Có chế mới có hóa (nguyên lý)",
      "Nguyên lý chế hóa: một hành quá vượng cần bị chế (khắc) mới chuyển hóa thành dụng được; không chế thì vượng thành họa, chế quá thì diệt. Hóa là kết quả của chế đúng mức, không phải tự nhiên mà có.",
      "Phán đoán định tính mức vượng của hành đích và lực của hành chế trong toàn cục.",
      "Khung luận mọi quan hệ khắc: quan chế tỷ kiếp, thực chế sát, tài chế ấn đều phải xét đủ/thừa/thiếu.",
      "Chế mà hành chế bị hợp trói hoặc nhập mộ thì chế danh nghĩa mà không thật.",
      DT, False,
      "muc_che(hanh_che, hanh_dich, toan_cuc) == 'vua_du'"),
    R("MP038", "che_hoa", "Thông quan hóa khắc thành sinh",
      "Khi hai hành tương khắc, hành trung gian mà hành khắc sinh ra và nó sinh tiếp hành bị khắc sẽ thông quan, biến khắc thành chuỗi sinh (ví dụ kim khắc mộc, thủy thông quan: kim sinh thủy, thủy sinh mộc).",
      "Tồn tại hành khắc và hành bị khắc trong cục, đồng thời có hành thông quan xuất hiện (can hoặc tàng can).",
      "Hóa giải xung đột trong mệnh: quan-ấn, tài-quan-ấn là các chuỗi thông quan kinh điển.",
      "Hành thông quan bị khắc chế ngược hoặc quá nhược thì thông quan đứt; thông quan quá vượng thành thiên lệch mới.",
      DT, True, "co_thong_quan()"),
    R("MP039", "che_hoa", "Quan ấn tương sinh hóa quan",
      "Chính quan sinh chính ấn, chính ấn sinh nhật chủ: áp lực của quan được hóa thành sinh trợ, là chuỗi chế hóa đẹp của Tử Bình lẫn Manh Phái.",
      "Có chính quan và chính ấn cùng xuất hiện.",
      "Chủ công danh bền, học vấn gắn chức vụ, được tổ chức bảo trợ.",
      "Tài phá ấn hoặc thương quan khắc quan làm đứt chuỗi; ấn quá vượng thành ỷ lại.",
      TP_DUNG, True,
      "co_thap_than('chinh_quan') and co_thap_than('chinh_an')"),
    R("MP040", "che_hoa", "Sát ấn tương sinh hóa sát",
      "Thất sát sinh thiên ấn, thiên ấn sinh nhật chủ (hoặc thiên ấn chế thực thương để bảo vệ sát): sát được hóa thành quyền uy có mưu lược.",
      "Có thất sát và thiên ấn cùng xuất hiện.",
      "Chủ quyền lực, mưu lược, nghề đặc thù (quân đội, y tế, kỹ thuật) theo luận cổ điển.",
      "Thiên ấn đoạt thực quá mức làm mất đường biểu đạt; tài sinh sát quá vượng phá cân bằng.",
      YH, True,
      "co_thap_than('that_sat') and co_thap_than('thien_an')"),
    R("MP041", "che_hoa", "Chế sát thành hóa cần thực thương có gốc",
      "Thực thương chế sát chỉ thành hóa khi thực thương thông căn và sát không quá vượng; chế danh nghĩa (thực thương hư phù) không hóa được sát thật.",
      "Có thực thương và thất sát, đồng thời nhật chủ thông căn (proxy cho nền lực).",
      "Phân biệt cách thực thần chế sát thật với giả cách; quyết định luận uy quyền hay áp lực.",
      "Ấn chế thực thương, hoặc sát được tài sinh quá vượng, làm chế hóa thất bại.",
      TP_DUNG, True,
      "(co_thap_than('thuc_than') or co_thap_than('thuong_quan')) and co_thap_than('that_sat') and thong_can()"),
    R("MP042", "che_hoa", "Tài sinh quan thành chuỗi",
      "Tài sinh quan sát: tiền của nuôi quyền vị, hoặc dùng tài nguyên đổi địa vị. Chuỗi tài-quan đầy đủ là một đường tác công sinh.",
      "Có chính tài/thiên tài và chính quan/thất sát cùng xuất hiện.",
      "Chủ giàu rồi sang, kinh doanh gắn quyền lực, hôn nhân luận tài quan song mỹ theo cổ điển.",
      "Thể nhược không gánh nổi chuỗi tài sinh quan (tài quan đều là Dụng khắc hao) thì thành áp lực kép.",
      YH, True,
      "(co_thap_than('chinh_tai') or co_thap_than('thien_tai')) and (co_thap_than('chinh_quan') or co_thap_than('that_sat'))"),
    R("MP043", "che_hoa", "Ấn quá vượng cần tài chế (proxy đếm)",
      "Ấn tinh xuất hiện nhiều mà thực thương/tài ít thì ấn át đường biểu đạt; tài chế ấn là thuốc. Proxy đếm: ấn >= 3 lần xuất hiện.",
      "Tổng số lần xuất hiện chính ấn + thiên ấn >= 3 (can + tàng can).",
      "Luận ỷ lại, chậm hành động, học nhiều làm ít nếu không có tài chế; có tài chế thì cân bằng.",
      "Nhật chủ nhược cần ấn thì ấn nhiều là cứu, không phải bệnh; proxy không xét vượng suy nên chỉ sàng lọc.",
      DT, True,
      "dem_thap_than('chinh_an') + dem_thap_than('thien_an') >= 3"),
    R("MP044", "che_hoa", "Hợp hóa cần nguyệt lệnh trợ hóa khí",
      "Thiên can hợp chỉ hóa thành hành mới khi nguyệt lệnh (chi tháng) thuộc hoặc sinh hành hóa khí và hóa khí thông căn; thiếu điều kiện thì chỉ là hợp trói.",
      "Có cặp can hợp trong tứ trụ và hành bản khí chi tháng bằng hành hóa khí của cặp hợp đó.",
      "Hóa thành công thì thập thần tính lại theo hành mới, cục diện đổi hẳn (ví dụ hợp hóa tài/quan).",
      "Can hợp bị xung phá, tranh hợp, hoặc hóa khí bị khắc mạnh thì hóa thất bại, quay về hợp trói (MP045).",
      TM2 + " mục luận thập can hóa khí", True,
      "hop_hoa_co_lenh()"),
    R("MP045", "che_hoa", "Hợp mà không hóa là hợp trói",
      "Cặp can hợp không đủ điều kiện hóa thì hai can trói nhau, giảm công dụng gốc của cả hai; chữ bị trói là Dụng thì mất dụng, là kỵ thì giảm hung.",
      "Có cặp can hợp trong tứ trụ nhưng không có nguyệt lệnh trợ hóa khí.",
      "Luận ràng buộc, trì trệ ở lĩnh vực của chữ bị trói; vận xung phá hợp thì giải trói.",
      "Một trong hai can bị xung phá trước thì hợp tự giải; hợp với nhật chủ thành hợp lấy (MP018/MP019) xét riêng.",
      TM2 + " mục luận thập can hợp", True,
      "co_cap_hop_can() and not hop_hoa_co_lenh()"),
    R("MP046", "che_hoa", "Chế quá độ phản tác dụng",
      "Chế vượt mức cần thiết thì hành bị chế diệt, hành chế thành họa mới: thực thương chế sát quá tay mất quyền, quan chế tỷ kiếp quá tay hại thân, tài chế ấn quá tay mất chỗ dựa.",
      "Phán đoán định tính tỷ lệ lực giữa hành chế và hành bị chế, gồm lệnh tháng và thông căn.",
      "Quyết định điểm dừng của mọi tác công chế; là lý do cùng một cấu trúc có mệnh đắc, mệnh bại.",
      "Vận niên bổ hành bị chế hoặc chế hành chế thì cân bằng lập lại.",
      DT, False,
      "ty_le_luc(hanh_che, hanh_bi_che) > nguong_che_qua_do"),
    R("MP047", "che_hoa", "Sinh quá độ: mẫu từ diệt tử (proxy)",
      "Sinh quá mức cũng thành họa: ấn sinh thân quá vượng át thực thương, tỷ kiếp sinh thực thương quá vượng hao thân. Proxy: ấn + tỷ kiếp chiếm đa số tuyệt đối.",
      "Tổng số lần xuất hiện Thể >= 7 (can + tàng can) theo proxy đếm.",
      "Luận vượng cực cần tiết/chế (thực thương, tài, quan) thay vì thêm sinh trợ.",
      "Proxy bỏ qua lệnh tháng: Thể nhiều nhưng lệnh khắc Thể thì chưa chắc vượng thật.",
      DT, True, "dem_the() >= 7"),
    R("MP048", "che_hoa", "Cân bằng chế hóa: quan có chế, tài có nguồn",
      "Cục diện cân bằng khi quan sát có thực thương/ấn hóa giải và tài có thực thương sinh nguồn: mọi Dụng đều có đường chế hóa, không chữ nào vượng độc.",
      "Có quan sát kèm thực thương hoặc ấn, đồng thời có tài kèm thực thương.",
      "Luận mệnh cục lưu thông, tài quan song toàn theo cổ điển.",
      "Một mắt xích bị hợp trói/nhập mộ/xuyên phá thì cân bằng chỉ còn danh nghĩa.",
      DT, True,
      "(co_thap_than('chinh_quan') or co_thap_than('that_sat')) and (co_thap_than('thuc_than') or co_thap_than('thuong_quan') or co_thap_than('chinh_an') or co_thap_than('thien_an')) and (co_thap_than('chinh_tai') or co_thap_than('thien_tai')) and (co_thap_than('thuc_than') or co_thap_than('thuong_quan'))"),

    # ---------------- Hình Xung Hợp Xuyên ----------------
    R("MP049", "hinh_xung_hop_xuyen", "Thiên can ngũ hợp",
      "Năm cặp can hợp: Giáp-Kỷ hợp hóa thổ, Ất-Canh hóa kim, Bính-Tân hóa thủy, Đinh-Nhâm hóa mộc, Mậu-Quý hóa hỏa. Hành hóa chỉ là ứng viên, thành hóa theo MP044.",
      "Hai can trong tứ trụ thuộc một trong năm cặp trên.",
      "Nền của hợp lấy, hợp giữ, hợp trói và hợp hóa trong mọi nhóm luật.",
      "Tranh hợp (một can hợp hai can), đố hợp, can bị xung phá làm hợp suy.",
      TM2 + " mục luận thập can hợp", True, "co_cap_hop_can()"),
    R("MP050", "hinh_xung_hop_xuyen", "Thiên can xung",
      "Can cách nhau sáu vị tương xung: Giáp-Canh, Ất-Tân, Bính-Nhâm, Đinh-Quý. Xung can nhẹ hơn xung chi, chủ động ở bề mặt (danh, việc lộ).",
      "Hai can trong tứ trụ thuộc một trong bốn cặp xung trên.",
      "Luận va chạm trực tiếp giữa hai thập thần lộ can; xung phá hợp can là ứng dụng chính.",
      "Một can được hợp giữ hoặc thông căn mạnh thì xung không phá được; Mậu/Kỷ không có đối xung trực tiếp theo quy ước này.",
      TM2, True, "co_cap_xung_can()"),
    R("MP051", "hinh_xung_hop_xuyen", "Địa chi lục hợp",
      "Sáu cặp lục hợp: Tý-Sửu, Dần-Hợi, Mão-Tuất, Thìn-Dậu, Tỵ-Thân, Ngọ-Mùi. Lục hợp chủ giữ, trói, hợp về phía nhau; hành hóa của từng cặp còn tranh luận ở Ngọ-Mùi.",
      "Hai chi trong tứ trụ thuộc một trong sáu cặp trên.",
      "Nền của hợp lấy/hợp giữ/hợp trói/hợp khố và giải xung, giải hình.",
      "Xung mạnh phá hợp; hợp mà một bên nhập mộ hoặc bị xuyên thì lực giữ giảm.",
      TM2 + " mục luận chi nguyên lục hợp", True, "co_cap_hop()"),
    R("MP052", "hinh_xung_hop_xuyen", "Tam hợp cục",
      "Bốn cục tam hợp: Thân-Tý-Thìn thủy, Hợi-Mão-Mùi mộc, Dần-Ngọ-Tuất hỏa, Tỵ-Dậu-Sửu kim; đủ ba chi thì hành cục vượng mạnh, thập thần của hành cục nổi bật.",
      "Cả ba chi của một cục cùng xuất hiện trong tứ trụ.",
      "Luận hành cục thành thập thần chủ đạo (tài cục, quan cục, ấn cục, thực thương cục, tỷ kiếp cục).",
      "Cục bị xung phá đế vượng, hoặc hành cục là kỵ thần thì vượng thành họa; thiếu một chi chỉ là bán hợp (MP053).",
      TM2 + " mục luận chi nguyên tam hợp", True, "co_tam_hop()"),
    R("MP053", "hinh_xung_hop_xuyen", "Bán hợp (đế vượng + sinh/mộ địa)",
      "Đế vượng đi cùng sinh địa hoặc mộ địa của cùng hành là bán hợp, lực yếu hơn tam hợp đủ bộ nhưng vẫn dẫn hành cục, chờ vận niên điền thực thành cục.",
      "Có đế vượng và (sinh địa hoặc mộ địa) của một hành, nhưng chưa đủ ba chi.",
      "Luận tiềm năng hành cục; ứng kỳ điền thực ở MP064.",
      "Sinh địa + mộ địa mà thiếu đế vượng không thành bán hợp theo quy ước này; đế vượng bị xung/hợp trói làm bán hợp suy.",
      TM2 + " mục luận chi nguyên tam hợp", True, "co_ban_hop()"),
    R("MP054", "hinh_xung_hop_xuyen", "Tam hội phương cục",
      "Bốn phương cục tam hội: Dần-Mão-Thìn mộc (đông), Tỵ-Ngọ-Mùi hỏa (nam), Thân-Dậu-Tuất kim (tây), Hợi-Tý-Sửu thủy (bắc); lực hội mạnh nhất về khí phương, hơn tam hợp về độ thuần.",
      "Cả ba chi của một phương cục cùng xuất hiện.",
      "Hành hội thành khí chủ đạo toàn cục, thường xét tòng cách hoặc chuyên vượng cách.",
      "Hội mà nhật chủ không tòng cũng không chế được thì áp lực cực lớn; thiếu một chi chỉ là hội một phần, lực giảm mạnh.",
      TM2, True, "co_tam_hoi()"),
    R("MP055", "hinh_xung_hop_xuyen", "Địa chi lục xung",
      "Sáu cặp lục xung: Tý-Ngọ, Sửu-Mùi, Dần-Thân, Mão-Dậu, Thìn-Tuất, Tỵ-Hợi. Xung chủ động, phá, khai, di chuyển; mạnh yếu tùy chữ bị xung là Thể hay Dụng, khách hay chủ.",
      "Hai chi trong tứ trụ thuộc một trong sáu cặp trên.",
      "Nền của xung chế, khai khố, xung cung phu thê, ứng kỳ xung động.",
      "Hợp giữ một bên giải xung một phần (tham hợp vong xung); xung mà hai bên đều yếu thành xung tán.",
      TM2 + " mục luận xung kích", True, "co_cap_xung()"),
    R("MP056", "hinh_xung_hop_xuyen", "Tam hình Dần-Tỵ-Thân",
      "Dần, Tỵ, Thân tương hình (hình vô ân): ba chi đều chứa hành khắc nhau, hình đủ bộ chủ cọ xát mạnh, pháp lý, thương tổn, cũng chủ chế đắc nếu hình đúng chữ Dụng khách vị.",
      "Ít nhất hai trong ba chi Dần, Tỵ, Thân xuất hiện; đủ ba là tam hình toàn bộ.",
      "Luận hình chế (MP021) với cường độ cao; Dần-Thân còn kiêm xung, Tỵ-Thân kiêm hợp nên quan hệ chồng chéo.",
      "Một chi được lục hợp giữ (Tỵ-Thân hợp) làm hình chuyển thành hợp một phần; thiếu chi thứ ba lực giảm.",
      TM2 + " mục luận tam hình", True,
      "dem_trong(['Dan', 'Ty2', 'Than']) >= 2"),
    R("MP057", "hinh_xung_hop_xuyen", "Tam hình Sửu-Tuất-Mùi và Tý-Mão hình",
      "Sửu, Tuất, Mùi tương hình (hình trì thế) gắn với khố thổ; Tý-Mão tương hình (hình vô lễ) là cặp hình hai chi. Cả hai đều là hình chế nhưng tính chất khác tam hình Dần-Tỵ-Thân.",
      "Ít nhất hai trong Sửu, Tuất, Mùi xuất hiện, hoặc Tý và Mão cùng xuất hiện.",
      "Hình khố thổ luận tranh chấp tài sản/đất đai và khai khố một phần; Tý-Mão hình luận quan hệ, lễ nghĩa, đào hoa theo cổ điển.",
      "Hợp giải hình: Tý được Sửu hợp, Mão được Tuất hợp thì hình giảm; khố được xung khai thì hình chuyển xung.",
      TM2 + " mục luận tam hình", True,
      "dem_trong(['Suu', 'Tuat', 'Mui']) >= 2 or (co_chi('Ty') and co_chi('Mao'))"),
    R("MP058", "hinh_xung_hop_xuyen", "Tự hình Thìn, Ngọ, Dậu, Hợi",
      "Thìn gặp Thìn, Ngọ gặp Ngọ, Dậu gặp Dậu, Hợi gặp Hợi là tự hình: chữ tự cọ xát với chính nó, chủ tự hao, lặp lại, bế tắc nội tại tùy thập thần của chi đó.",
      "Một trong bốn chi Thìn, Ngọ, Dậu, Hợi xuất hiện từ hai lần trở lên.",
      "Luận lĩnh vực của chi tự hình (tùy thập thần/vị trí) tự gây hao tổn; Thìn tự hình còn động thủy khố.",
      "Vận niên hợp/xung chi tự hình có thể giải hoặc kích hoạt; tự hình ở khách vị xa chủ vị lực nhẹ hơn.",
      TM2 + " mục luận tam hình", True, "co_tu_hinh()"),
    R("MP059", "hinh_xung_hop_xuyen", "Lục hại / lục xuyên",
      "Sáu cặp hại/xuyên: Tý-Mùi, Sửu-Ngọ, Dần-Tỵ, Mão-Thân, Thìn-Hợi, Dậu-Tuất. Tử Bình gọi lục hại, Manh Phái hay gọi lục xuyên và dùng như tác công xuyên chế.",
      "Hai chi trong tứ trụ thuộc một trong sáu cặp trên.",
      "Chữ bị xuyên giảm công dụng; xuyên cung phu thê, xuyên Lộc/Nhận luận tổn hại tương ứng.",
      "Quan hệ hợp/xung mạnh hơn lấn át xuyên; xuyên chữ kỵ thần lại thành chế đắc.",
      TM2 + " mục luận lục hại", True, "co_cap_xuyen()"),
    R("MP060", "hinh_xung_hop_xuyen", "Hợp xung cùng gặp: tham hợp vong xung",
      "Khi một chi vừa hợp vừa xung, cổ điển luận tham hợp vong xung: hợp giữ làm xung yếu đi, nhưng mức độ tùy lực hợp, lực xung và vị trí; không phải lúc nào hợp cũng thắng xung.",
      "Phán đoán định tính lực tương đối của cặp hợp và cặp xung cùng chia một chi.",
      "Quyết định chữ đích còn bị xung phá/khai khố hay được hợp giữ; sai bước này đảo kết luận ứng kỳ.",
      "Vận niên tăng lực xung hoặc phá hợp thì cán cân đổi chiều.",
      TM2, False,
      "luc_hop(chi_chung) >= luc_xung(chi_chung)"),

    # ---------------- Ứng Kỳ ----------------
    R("MP061", "ung_ky", "Lưu niên xung chi ngày (cung phu thê động)",
      "Chi lưu niên lục xung chi ngày làm động cung phu thê và chữ ở chi ngày: ứng kỳ biến động hôn nhân, chỗ ở, hoặc chữ Dụng/Thể tàng trong chi ngày xuất ra làm việc.",
      "Chi lưu niên lục xung chi ngày của nguyên cục.",
      "Dự báo năm biến động theo thập thần tàng trong chi ngày và quan hệ khách/chủ của xung.",
      "Chi ngày được hợp giữ trong nguyên cục thì xung bị giảm; xung mà đại vận không phối thì chỉ là động nhẹ.",
      MP, True, "xung(chi_luu_nien, chi_ngay)"),
    R("MP062", "ung_ky", "Lưu niên hợp chi ngày",
      "Chi lưu niên lục hợp chi ngày là hợp giữ/hợp lấy cung phu thê: ứng kỳ kết hôn, gắn kết, hoặc chữ chi ngày bị trói không phát.",
      "Chi lưu niên lục hợp chi ngày.",
      "Luận năm gắn kết hôn nhân/hợp tác; nếu chi ngày chứa Dụng cần phát thì hợp thành trói, luận trì hoãn.",
      "Nguyên cục chi ngày đã bị xung mạnh thì hợp lưu niên khó giữ; tranh hợp với chi khác làm ứng kỳ lệch.",
      MP, True, "hop_chi(chi_luu_nien, chi_ngay)"),
    R("MP063", "ung_ky", "Lưu niên xung khai khố",
      "Chi lưu niên xung chi khố trong nguyên cục (Thìn-Tuất, Sửu-Mùi) khai khố: ứng kỳ phát của thập thần chứa trong khố, điển hình là tài khố khai phát tài, quan khố khai đắc quyền.",
      "Chi lưu niên xung một chi khố có trong nguyên cục.",
      "Xác định năm phát theo loại khố (tài/quan/thực thương/ấn) và vị trí khách/chủ của khố.",
      "Khố bị hợp giữ chặt thì xung khai một phần; khố chứa kỵ thần thì khai thành họa; đại vận khắc hành trong khố làm phát giảm.",
      MP, True, "luu_nien_xung_kho()"),
    R("MP064", "ung_ky", "Lưu niên điền thực tam hợp",
      "Nguyên cục có bán hợp, lưu niên (hoặc đại vận) bổ chi còn thiếu thành tam hợp đủ bộ: hành cục thành hình, ứng kỳ theo thập thần của hành cục.",
      "Chi lưu niên là chi còn thiếu của một tam hợp mà nguyên cục đã có hai chi (gồm đế vượng).",
      "Năm hành cục phát mạnh: tài cục phát tài, quan cục đắc quyền, ấn cục đắc trợ, tỷ kiếp cục tranh đoạt tùy cục.",
      "Đế vượng bị xung/hợp trói trong năm đó thì cục thành mà không phát; hành cục là kỵ thì ứng hung.",
      MP, True, "luu_nien_dien_thuc_tam_hop()"),
    R("MP065", "ung_ky", "Lưu niên xuất hiện thập thần Dụng",
      "Can lưu niên là tài hoặc quan sát (Dụng lộ diện) là ứng kỳ bề mặt của tài quan, mạnh khi nguyên cục đã có sẵn cấu trúc tác công chờ chữ này kích hoạt.",
      "Thập thần của can lưu niên so với nhật chủ thuộc {chính tài, thiên tài, chính quan, thất sát}.",
      "Xác định năm tài/quan lộ diện; kết hợp chi lưu niên tác động vào chữ làm công để định mức độ.",
      "Can Dụng bị hợp trói với can nguyên cục hoặc bị xung phá thì lộ mà không đắc; Thể nhược gặp tài quan lộ thành áp lực.",
      YH, True,
      "thap_than_cua(can_luu_nien) in ('chinh_tai', 'thien_tai', 'chinh_quan', 'that_sat')"),
    R("MP066", "ung_ky", "Đại vận tác động vào chữ làm công",
      "Đại vận mười năm đặt bối cảnh: chi đại vận xung/hợp/hình/xuyên vào chi chứa chữ làm công chính (chi tháng, chi ngày) thì cả thập niên lĩnh vực đó động.",
      "Chi đại vận có quan hệ xung, hợp, hình hoặc xuyên với chi tháng hoặc chi ngày.",
      "Phân kỳ vận trình: vận đắc công, vận phá công; lưu niên trong vận chỉ là điểm kích hoạt năm.",
      "Đại vận can chi đều là kỵ mà chỉ xét chi thì kết luận lệch; phải xét cả can vận và thập thần vận.",
      TM2 + " mục luận đại vận", True,
      "xung(chi_dai_van, chi_ngay) or hop_chi(chi_dai_van, chi_ngay) or hinh(chi_dai_van, chi_ngay) or xuyen(chi_dai_van, chi_ngay) or xung(chi_dai_van, chi_thang) or hop_chi(chi_dai_van, chi_thang)"),
    R("MP067", "ung_ky", "Lưu niên đưa nhật chủ nhập mộ hoặc khai mộ",
      "Chi lưu niên là mộ địa của hành nhật chủ thì năm đó thân nhập mộ (thu tàng, bế tắc); ngược lại lưu niên xung mộ địa sẵn có trong nguyên cục thì khai mộ thoát bế tắc.",
      "Chi lưu niên là khố/mộ của hành nhật chủ, hoặc lưu niên xung chi mộ của nhật chủ trong nguyên cục.",
      "Luận năm thu mình/tích lũy so với năm bộc phát sau bế tắc.",
      "Nhập mộ mà mộ là tài khố chủ vị có thể là nhập kho đắc tài, không thuần hung; xét thập thần của mộ địa.",
      MP, True,
      "kho_cua(chi_luu_nien, hanh_nhat_chu) or luu_nien_khai_mo_nhat_chu()"),
    R("MP068", "ung_ky", "Lưu niên hình hoặc xuyên chi ngày",
      "Chi lưu niên hình hoặc xuyên chi ngày là ứng kỳ cọ xát ngầm ở cung phu thê/chủ vị: tranh chấp, hao tổn khó thấy hơn xung trực tiếp.",
      "Chi lưu niên có quan hệ hình hoặc xuyên với chi ngày.",
      "Luận năm trắc trở hôn nhân/sức khỏe/chỗ ở theo cổ điển, mức độ nhẹ hơn xung nhưng kéo dài.",
      "Chi ngày được hợp giữ giải hình/xuyên một phần; đại vận tốt phối hợp thì chỉ là cọ xát nhỏ.",
      MP, True,
      "hinh(chi_luu_nien, chi_ngay) or xuyen(chi_luu_nien, chi_ngay)"),
    R("MP069", "ung_ky", "Tuế vận cùng xung một chi (tuế vận tịnh lâm)",
      "Đại vận và lưu niên cùng xung một chi trong nguyên cục (đặc biệt chi ngày hoặc chi khố) thì lực xung gấp bội: ứng kỳ biến động lớn, khai khố mạnh hoặc phá cục.",
      "Chi đại vận và chi lưu niên cùng lục xung chi ngày (hoặc cùng một chi đích).",
      "Đánh dấu năm bước ngoặt: phát lớn nếu xung khai khố Dụng, họa lớn nếu xung phá Thể/cung phu thê không cứu.",
      "Chi đích được hợp giữ hoặc hành xung bị chế thì lực gấp bội giảm; tuế vận cùng hợp cũng xét tương tự nhưng luận giữ.",
      TM2 + " mục luận tuế vận", True,
      "xung(chi_dai_van, chi_ngay) and xung(chi_luu_nien, chi_ngay)"),
    R("MP070", "ung_ky", "Lưu niên can hợp nhật chủ",
      "Can lưu niên hợp nhật chủ là ứng kỳ hợp lấy/hợp giữ theo thập thần của can lưu niên: hợp tài đắc tài, hợp quan đắc quyền, hợp ấn đắc trợ, hợp tỷ kiếp tranh hợp.",
      "Can lưu niên hợp thiên can với nhật chủ theo ngũ hợp.",
      "Xác định năm gắn kết với lĩnh vực của thập thần can lưu niên; hôn nhân luận hợp cung/can phu thê phối hợp.",
      "Can lưu niên bị xung phá hoặc tranh hợp với can nguyên cục thì hợp không thành; hợp hóa khí kỵ thì đổi luận.",
      MP, True, "hop_can(can_luu_nien, nhat_chu)"),
    R("MP071", "ung_ky", "Lưu niên hợp trói hoặc xung phá chữ làm công",
      "Chữ đang làm công trong nguyên cục (ví dụ chi tháng chứa quan/tài đang được chế) bị lưu niên hợp trói thì công đình trệ năm đó; bị lưu niên xung phá thì công đứt hoặc bộc phát tùy chữ đích.",
      "Chi lưu niên lục hợp hoặc lục xung chi tháng (vị trí làm công chính theo quy ước demo).",
      "Luận năm trì hoãn (hợp trói) so với năm biến động (xung phá) của lĩnh vực đang tác công.",
      "Nếu chi tháng không phải chữ làm công chính của mệnh cụ thể thì luật này không áp; phải xác định chữ làm công trước.",
      MP, True,
      "hop_chi(chi_luu_nien, chi_thang) or xung(chi_luu_nien, chi_thang)"),
    R("MP072", "ung_ky", "Nguyên tắc ứng kỳ: vận niên phải chạm chữ làm công",
      "Không phải mọi xung hợp của vận niên đều ứng: ứng kỳ chỉ thành khi đại vận/lưu niên tác động đúng chữ đang làm công (hoặc chữ đích của tác công) trong nguyên cục; xung hợp vào chữ nhàn thì chỉ là động nhẹ.",
      "Phán đoán định tính việc xác định chữ làm công chính của mệnh cụ thể trước khi xét vận niên.",
      "Nguyên tắc chống lạm dụng ứng kỳ: giảm dự báo tràn lan, buộc nêu cơ chế tác công trước khi nêu năm ứng.",
      "Mệnh không có tác công rõ (Thể Dụng đều nhàn) thì ứng kỳ luận theo dụng thần phù ức của Tử Bình thay thế.",
      MP, False,
      "chu_lam_cong_chinh in chu_bi_van_nien_tac_dong"),
]


def kiem_tra_schema(rules):
    loi = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        loi.append("id trùng lặp")
    for r in rules:
        for truong in TRUONG_BAT_BUOC:
            if truong not in r or r[truong] in (None, ""):
                loi.append(f"{r.get('id', '?')}: thiếu trường {truong}")
        if r["nhom"] not in NHOM_HOP_LE:
            loi.append(f"{r['id']}: nhóm không hợp lệ {r['nhom']}")
        if r["do_tin_cay_nguon"] not in ("da_doi_chieu", "dien_giai"):
            loi.append(f"{r['id']}: do_tin_cay_nguon không hợp lệ")
        if not isinstance(r["kiem_dinh_duoc_bang_code"], bool):
            loi.append(f"{r['id']}: kiem_dinh_duoc_bang_code phải là bool")
    dem_nhom = Counter(r["nhom"] for r in rules)
    for nhom in NHOM_HOP_LE:
        if dem_nhom[nhom] < 6:
            loi.append(f"nhóm {nhom} chỉ có {dem_nhom[nhom]} luật (< 6)")
    if len(rules) < 60:
        loi.append(f"tổng số luật {len(rules)} < 60")
    return loi


def thong_ke(rules):
    return {
        "tong": len(rules),
        "theo_nhom": dict(sorted(Counter(r["nhom"] for r in rules).items())),
        "kiem_dinh_duoc_bang_code": sum(
            1 for r in rules if r["kiem_dinh_duoc_bang_code"]),
        "khong_kiem_dinh_duoc_bang_code": sum(
            1 for r in rules if not r["kiem_dinh_duoc_bang_code"]),
        "theo_do_tin_cay_nguon": dict(sorted(
            Counter(r["do_tin_cay_nguon"] for r in rules).items())),
    }


def viet_rulebook(rules, duong_dan):
    dong = [
        "# RULEBOOK — Bộ quy tắc Manh Phái & Tử Bình cổ điển (J0169)",
        "",
        "Mọi luật dưới đây là **diễn giải tiếng Việt tự viết** từ giáo lý cổ điển",
        "thuộc phạm vi công cộng; không có trích dẫn nguyên văn. Nguồn từng luật",
        "ghi ở cuối mỗi mục; xem `NGUON.md` để biết bản công khai của cổ thư.",
        "Bản máy đọc được là `rules.json` (cùng nội dung, đủ 11 trường/luật).",
        "",
    ]
    for nhom in ["the_dung", "tac_cong", "kho_mo", "che_hoa",
                 "hinh_xung_hop_xuyen", "ung_ky"]:
        luat_nhom = [r for r in rules if r["nhom"] == nhom]
        dong += [f"## {NHOM_HIEN_THI[nhom]} — {len(luat_nhom)} luật", ""]
        for r in luat_nhom:
            kiem = "có" if r["kiem_dinh_duoc_bang_code"] else "không"
            dong += [
                f"### {r['id']} — {r['ten']}",
                "",
                f"- **Phát biểu:** {r['phat_bieu']}",
                f"- **Điều kiện:** {r['dieu_kien']}",
                f"- **Kết luận:** {r['ket_luan']}",
                f"- **Điều kiện phá:** {r['dieu_kien_pha']}",
                f"- **Nguồn:** {r['nguon']} (độ tin cậy nguồn: {r['do_tin_cay_nguon']})",
                f"- **Kiểm định được bằng code:** {kiem}",
                f"- **Giả mã:** `{r['ma_gia_code']}`",
                "",
            ]
    with open(duong_dan, "w", encoding="utf-8") as f:
        f.write("\n".join(dong))


def viet_summary(rules, duong_dan):
    tk = thong_ke(rules)
    dong = [
        "# SUMMARY — J0169",
        "",
        f"Tổng số luật: **{tk['tong']}** "
        f"(kiểm định được bằng code: {tk['kiem_dinh_duoc_bang_code']}, "
        f"không: {tk['khong_kiem_dinh_duoc_bang_code']}).",
        "",
        "| Nhóm | Số luật |",
        "|---|---|",
    ]
    for nhom in ["the_dung", "tac_cong", "kho_mo", "che_hoa",
                 "hinh_xung_hop_xuyen", "ung_ky"]:
        dong.append(f"| {NHOM_HIEN_THI[nhom]} (`{nhom}`) | {tk['theo_nhom'][nhom]} |")
    dong += [
        "",
        "Mọi luật đều là diễn giải từ cổ thư công cộng, không trích nguyên văn",
        f"(do_tin_cay_nguon = dien_giai: {tk['theo_do_tin_cay_nguon'].get('dien_giai', 0)}/{tk['tong']}).",
        "Code: `bazi_relations.py` (bảng can chi), `build_rules.py` (sinh rules.json),",
        "`apply_rules_demo.py` (demo trên tứ trụ tự tạo), `test_bazi_relations.py`.",
        "Kết luận chính và khoảng trống: xem `TONG_HOP.md` và `KHOANG_TRONG.md`.",
        "",
    ]
    assert len(dong) <= 30, f"SUMMARY.md {len(dong)} dòng > 30"
    with open(duong_dan, "w", encoding="utf-8") as f:
        f.write("\n".join(dong))


def main():
    goc = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    loi = kiem_tra_schema(RULES)
    if loi:
        raise SystemExit("Lỗi schema:\n- " + "\n- ".join(loi))
    with open(os.path.join(goc, "rules.json"), "w", encoding="utf-8") as f:
        json.dump(RULES, f, ensure_ascii=False, indent=2)
        f.write("\n")
    viet_rulebook(RULES, os.path.join(goc, "RULEBOOK.md"))
    viet_summary(RULES, os.path.join(goc, "SUMMARY.md"))
    print(json.dumps(thong_ke(RULES), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
