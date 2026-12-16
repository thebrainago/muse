# TU_KIEM — J0137

## Cách làm và nguồn

- Pull muse-inbox ngày 2026-12-16 tới commit `e580b2f29b625501be44245702662ee2e4f4a32a`, đọc `jobs/J0137_muse05.md` làm hợp đồng việc.
- Clone công khai repo thebrainago/muse, kiểm kê tại HEAD `7c37efde7366a6026dd3860d3ae62f0b1f95d0cb`. Không sửa job cũ, không ghi vào thư mục alias khác, không push lên muse-inbox.
- `KIEM_KE.csv` và dữ liệu cho `CHUA_NOP.md` sinh bằng `code/kiem_ke.py`: đếm file/bytes đệ quy trong từng `runs/<alias>/<job>/`, đọc MANIFEST.json lấy job_type/status/finished_at, `git log -1` cho commit cuối chạm thư mục, đối chiếu `jobs/` (cả `.md` và `.txt`) theo cặp (alias, job).
- `BANG_SO_LIEU.csv` trích tay từ SUMMARY.md, INDEX.md và file TY_LE/TY_LE_NEN của từng job trong 21 job đề nêu; mỗi dòng ghi `file_nguon` là đường dẫn file chứa số chính. Kiểm tra bằng `code/bang_so_lieu.py`.
- `JOB_MOI_TU_0440.md` đọc toàn bộ thư mục kết quả và file đề của J0132, J0133, J0136; số file/bytes tính trực tiếp trên thư mục đã clone và khớp `KIEM_KE.csv`.

## Quy ước cột BANG_SO_LIEU.csv

- Một dòng cho mỗi bộ nghiệm lý/phép thử riêng: dòng gộp, dòng con theo mệnh đề/nhánh, và dòng chấm lại mẫu cũ đều tách dòng, nhãn ghi trong cột `loai`. Tổng 61 dòng cho 21 job; không phải 61 bằng chứng độc lập.
- `ty_le_trung`, `ty_le_nen` là số phần trăm (53.1 = 53,1%). `p_hoan_vi` là số thập phân. Không có số thì để trống, không ghi 0.
- `dang_ky_truoc`, `nhan_dinh_dong_bang_truoc`, `hoi_to`, `vuot_nen`: `co`/`khong`, trống khi file gốc không nói rõ. `mu`: `co`/`khong`/`mot_phan`.
- `vuot_nen` ghi theo kết luận/tiêu chí của job gốc khi job gốc có tiêu chí rõ (thường gồm cả p < 0,05); khi job gốc không kết luận mà có đủ hai tỷ lệ thì ghi theo phép so số. Ba dòng lệch giữa hai cách này được liệt kê dưới đây và script kiểm tra cũng báo đúng ba dòng đó.
- `so_ca_hoac_nguoi` là cỡ mẫu người/ca của phép thử; tử/mẫu mệnh đề hoặc ô chấm được (khi khác cỡ mẫu) nằm trong file nguồn của job gốc, không nhét vào cột này.

## Lệch số và điểm cần biết khi dùng bảng

- J0082: 68,8% (11/16 ca đoán được, mẫu 22) cao hơn nền 63,6% nên bảng ghi `vuot_nen=co` theo số, dù file gốc kết luận chưa vượt nền rõ rệt và không có p hoán vị.
- J0084, J0085, J0086: không có tỷ lệ nền định lượng và không có p, nên `vuot_nen` để trống; tỷ lệ trúng cao ở các dòng này (ví dụ J0085 trúng + trúng phần 94,4%) không so được với nền. J0085 chỉ 9/17 người được chấm số trên 54 nhận định.
- J0086: hai tử số điểm nhãn cùng tồn tại trong file gốc, 66,5/75 = 88,7% và 67/75 = 89,3% công bố, chênh do ca Napoleon; bảng dùng 88,7% và ghi lệch ở đây.
- J0106, J0109, J0113 và J0117-F1/F2: hoán vị chỉ cho trung bình/phân vị 95%, không cho p, nên `p_hoan_vi` để trống thay vì suy diễn.
- J0108: `ty_le_nen` dùng nền chéo, mốc chính của file gốc. Nếu dùng nền max(p, 1−p) của J0084 (77,0%) thì kết luận dòng tổng sẽ ngược lại; hai dòng ứng kỳ/phi ứng kỳ thiếu nền chéo gộp nên để trống nền, `vuot_nen` theo p và kết luận file gốc.
- J0112 và J0122: `ty_le_trung` là AUC quy đổi phần trăm cặp (J0112 sách bổ 59,9, siêu thần 48,0; J0122 sách bổ 52,7, siêu thần 47,3; nền 50,0), không phải tỷ lệ trúng ca thường. J0112 sách bổ ghi `vuot_nen=co` theo số nhưng p = 0,177, file gốc kết luận chưa vượt nền có ý nghĩa; J0122 sách bổ 52,7 > 50,0 nhưng bảng ghi `vuot_nen=khong` theo tiêu chí p của job gốc (p = 0,456).
- J0117: dòng gộp U1–U4 (21,7 > 15,8) và U4 (25,9 > 20,2) ghi `vuot_nen=co` theo so số, nhưng p gộp = 0,0549 ≥ 0,05 nên kết luận đăng ký trước của job gốc là không vượt nền; chỉ U2 đạt p < 0,05.
- J0121: V1 vượt nền lý thuyết riêng (29,4% > 17,9%) nhưng dòng gộp ứng kỳ V1–V4 không vượt nền chéo (13,5% < 16,7%, p = 0,897); không lấy dòng con thay dòng gộp.
- J0123: thiếu nền và p riêng cho H1/H2/L1/L2 và cho hai câu cố định, nên các ô đó để trống; chỉ dòng gộp cửa sổ có nền chéo 15,9% và p = 0,656.
- J0124: `hoi_to=co` vì mẫu và sự kiện đã biết từ J0123 trước khi đăng ký công thức đảng thế, dù công thức và nhận định được đóng băng trước khi tính; đây là phân loại của bản kiểm kê này, file gốc nhấn mạnh khâu đóng băng.
- J0132: dòng loại biến cố biên giới (23,3 > 17,2, p = 0,2268) và U1 tham khảo (20,0 > 12,9, p = 0,1568) ghi `vuot_nen=khong` theo tiêu chí đăng ký đòi p < 0,05, dù tỷ lệ trúng cao hơn nền chéo. Dòng U2 chính và hai dòng gộp với J0117 là các dòng Manh Phái duy nhất ngoài J0108/J0117 đạt p < 0,05.
- J0112 mù/đăng ký có mâu thuẫn nội bộ giữa các file của job gốc; bảng ghi `mu=mot_phan`, `dang_ky_truoc=khong` theo phần khoảng trống của chính job.
- J0084 và J0107: `hoi_to` để trống vì file gốc không tự gọi là hồi tố (luận mù trên nhân vật lịch sử); J0082 và J0084 `dang_ky_truoc` để trống vì file không nói rõ.

## Kiểm khớp

- `KIEM_KE.csv`: 96 dòng dữ liệu, khớp 18 + 17 + 22 + 19 + 20 thư mục theo alias; status đếm lại: done 89, completed 4, partial 2 (muse01/J0116, muse01/J0133), trống 1 (muse02/J0118, đúng lưu ý trong đề).
- `CHUA_NOP.md`: 136 file đề, 55 file chưa có thư mục đúng cặp (alias, job), trong đó 46 thuộc muse06–09; J0134 (muse03) và J0135 (muse04) chưa có trong repo, đúng lưu ý trong đề. J0100–J0104 không thấy file đề.
- `BANG_SO_LIEU.csv`: 61 dòng, đủ 21 job đề nêu, không thiếu job nào; `vuot_nen` co 12, khong 38, trống 11; 7 dòng p < 0,05; 14 dòng thiếu tỷ lệ nền, 30 dòng thiếu p. Số trong `SUMMARY.md` lấy từ các đếm này và từ `KIEM_KE.csv`, đã đối chiếu bằng code.
- Tỷ lệ phần trăm trong bảng giữ nguyên số file gốc công bố; ở các dòng có tử/mẫu rõ trong file nguồn (ví dụ J0132 U2 11/30 = 36,7%, J0136 gộp 61/120 = 50,8%, J0124 84/155 = 54,2%) tính lại khớp số công bố trong sai số làm tròn một chữ số thập phân. Trường hợp tính lại khác công bố duy nhất ghi nhận được là J0086 nêu trên.

## Giới hạn

- Kiểm kê chỉ đúng tại hai HEAD ghi ở trên; job nộp sau thời điểm clone (kể cả chính J0137 này, và J0138/J0139 khi nộp) sẽ làm bảng lệch đi.
- Bảng số liệu không chấm lại ca, không tính lại hoán vị từ dữ liệu thô của từng job; p và nền lấy từ file gốc, chỉ kiểm tra nhất quán nội bộ và tính lại tỷ lệ khi có tử/mẫu.
- Độ mỏng đo bằng bytes chỉ là cờ sàng lọc: SUMMARY dưới 1 KB có thể vẫn đủ số chính (ví dụ J0136), và thư mục lớn không bảo đảm kết luận bền (ví dụ J0132).
- Không đưa PDF, ảnh hay toàn văn sách vào kết quả; trích nguyên văn không quá 20 từ mỗi chỗ. Không luận lá số của chủ việc hay người đang sống.
