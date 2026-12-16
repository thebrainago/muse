# CHUA_NOP — Đề đã soạn nhưng chưa có kết quả trong repo thebrainago/muse

Đối chiếu ngày 2026-12-16: `jobs/` của muse-inbox (commit `e580b2f29b625501be44245702662ee2e4f4a32a`, 136 file đề `.md`/`.txt`) với `runs/*/` của repo muse (HEAD `7c37efde7366a6026dd3860d3ae62f0b1f95d0cb`, 96 thư mục job), khớp theo cặp (alias, job) bằng `code/kiem_ke.py`. Có 55 file đề chưa có thư mục `runs/<alias>/<job>/` tương ứng.

## 1. muse01–muse05: chưa nộp thật hoặc mới soạn

| Job | Alias | Ghi chú |
|---|---|---|
| J0134 | muse03 | Đã soạn, chưa có trong repo (biết trước theo đề J0137). |
| J0135 | muse04 | Đã soạn, chưa có trong repo (biết trước theo đề J0137). |
| J0137 | muse05 | Chính đề kiểm kê này; thư mục `runs/muse05/J0137/` được tạo khi nộp bản này. |
| J0138 | muse02 | Mới soạn trong lượt tổng hợp tối 16/12, chưa nộp. |
| J0139 | muse01 | Mới soạn trong lượt tổng hợp tối 16/12, chưa nộp. |
| J0034 | muse01 | Không có `runs/muse01/J0034/`; đã có bản của alias khác là `runs/muse04/J0034/`. |
| J0039 | muse01 | Không có `runs/muse01/J0039/`; đã có `runs/muse04/J0039/`. |
| J0044 | muse01 | Không có `runs/muse01/J0044/`; đã có `runs/muse04/J0044/`. |
| J0049 | muse01 | Không có `runs/muse01/J0049/`; đã có `runs/muse04/J0049/`. |

Bốn đề J0034/J0039/J0044/J0049 của muse01 nhiều khả năng là bản giao trùng số với muse04 ở lượt đầu; repo chỉ giữ bản muse04. Đây là nhận xét từ đối chiếu tên file, không có văn bản hủy đề trong `jobs/` để khẳng định.

## 2. muse06–muse09: nộp qua bundle, không đẩy lên repo theo thiết kế

46 đề sau có file trong `jobs/` nhưng không có thư mục trong `runs/`, đúng thiết kế nộp qua bundle của muse06–09:

- muse06 (12): J0012, J0023, J0032, J0057, J0064, J0069, J0078A, J0087, J0088, J0095, J0125, J0126.
- muse07 (12): J0014, J0024, J0033, J0058, J0065, J0070, J0075, J0089, J0090, J0096, J0127, J0128.
- muse08 (11): J0016, J0025, J0059, J0066, J0071, J0076, J0091, J0092, J0093, J0129, J0131.
- muse09 (11): J0017, J0026, J0060, J0067, J0072, J0078B, J0094, J0097, J0098, J0099, J0130.

Trong đó các khoảng đề J0137 nêu trước (J0064–J0067, J0069–J0072, J0075, J0076, J0078A/B, J0087–J0099, J0125–J0131) đều nằm trong danh sách trên. Riêng J0100–J0104: không thấy file đề trong `jobs/` của muse-inbox tại commit đã pull và cũng không có thư mục trong `runs/`; nếu các đề này đã soạn ở nơi khác thì kết quả của chúng, theo thiết kế muse06–09, cũng nộp qua bundle chứ không lên repo.

Lưu ý trùng số ở lượt đầu: một số số job của muse06–09 trùng số với job đã nộp của muse01–05 (ví dụ J0012, J0014, J0016, J0017, J0023–J0026, J0032, J0033, J0057–J0060). Bảng trên khớp theo cặp (alias, job) nên vẫn liệt kê bản muse06–09 là chưa có trong repo, dù số job đó đã xuất hiện dưới alias khác.

## 3. Chiều ngược: có trong runs/ nhưng không thấy file đề đúng alias

15 thư mục: muse01/J0003, muse01/J0017, muse01/J0026, muse01/J0060, muse03/J0012, muse03/J0016, muse03/J0023, muse03/J0025, muse03/J0032, muse03/J0057, muse03/J0059, muse05/J0014, muse05/J0024, muse05/J0033, muse05/J0058.

Trừ J0003 (không thấy file đề nào), các thư mục còn lại ứng với số job mà file đề trong `jobs/` ghi alias muse06–09; tức đề đã được giao lại cho muse01/muse03/muse05 làm và nộp lên repo, còn bản muse06–09 (nếu có) đi qua bundle. Vì vậy không nên đếm các số job này là "chưa làm" khi gộp kho; chỉ nên ghi là chưa có bản muse06–09 trong repo.
