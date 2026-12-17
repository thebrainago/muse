# J0146 — Tiêu chí xếp lớp (đăng ký trước)

Xếp lớp dựa nguồn công khai về sự nghiệp/tài sản, không dựa lá số, không dựa
đặc trưng Manh Phái. Mỗi ca trong `MAU.csv` có URL nguồn sinh (Astro-Databank
hoặc trang ghi rõ dữ kiện Astro-Databank + hạng Rodden) và URL nguồn nhãn
(Wikipedia/Wikidata/danh sách tài sản công khai) khi thu thập được; thiếu URL nhãn
riêng thì ghi rõ trong `THONG_TIN_NGUON.md` và hạ độ tin cậy của ca đó trong ghi chú.

## Lớp 1 — giàu lớn / doanh nhân thành đạt (`nhan_giau_lon = 1`)

Đạt ít nhất một tiêu chí khách quan, có nguồn công khai ghi:

1. Nhà sáng lập/đồng sáng lập hoặc chủ sở hữu chính của doanh nghiệp lớn
   (công ty niêm yết, tập đoàn, thương hiệu toàn quốc/quốc tế), hoặc
2. Tài sản đỉnh cao được nguồn công khai ghi ở mức tỷ phú USD (≥ 1 tỷ USD)
   hoặc tương đương lịch sử rõ ràng (ví dụ được ghi là một trong những người
   giàu nhất nước/thời của mình, chủ ngân hàng/đại điền sản/công nghiệp lớn), hoặc
3. Doanh nhân/chủ doanh nghiệp mà nguồn công khai ghi tài sản đỉnh cao
   ≥ 100 triệu USD kèm vai trò sáng lập/sở hữu doanh nghiệp lớn.

Kiểu sự nghiệp phụ thường là `doc_lap` (sáng lập/chủ), nhưng người thừa kế điều hành
doanh nghiệp lớn vẫn xếp lớp 1 nếu đạt tiêu chí tài sản/sở hữu; ghi `hon_hop` khi cần.

## Lớp 0 — đối chứng không giàu lớn (`nhan_giau_lon = 0`)

Người công khai cùng thời đại rộng (ưu tiên sinh 1800–1990) thuộc nghề lương/
chuyên môn/văn nghệ/thể thao/học thuật/công vụ, đồng thời:

1. Không phải nhà sáng lập/chủ doanh nghiệp lớn, không được nguồn công khai ghi
   là tỷ phú/đại phú; và
2. Nếu có ước tính tài sản công khai thì đỉnh tài sản < 100 triệu USD, hoặc
   tiểu sử công khai cho thấy thu nhập chủ yếu từ lương/phí chuyên môn/giải thưởng
   mà không có sở hữu doanh nghiệp lớn.

Loại khỏi lớp đối chứng: nguyên thủ/quân chủ có tài sản nhà nước không tách được,
người thừa kế tài sản lớn, vận động viên/nghệ sĩ hiện đại có tài sản công khai
≥ 100 triệu USD, và ca mà nhãn tài chính mơ hồ tới mức không xếp được khách quan.

## Loại trừ chung

- Giờ sinh Rodden C/DD/X, hoặc không rõ hạng: loại khỏi phân tích chính.
- Hạng B: loại khỏi phân tích chính (đặc trưng phụ thuộc trụ giờ).
- Ngày/giờ sinh tranh cãi giữa các nguồn mà không giải quyết được: loại, ghi vào
  khoảng trống nếu đã xét.
- Nhân vật riêng tư, chủ việc, người còn là trẻ em: loại.
