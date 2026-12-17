# THANG_LUC_v1 — Thang lực Chế/Hợp/Xung (muse05)

Định nghĩa tính được bằng code/thang_luc.py, đăng ký trước khi tra kết cục.

Mỗi quan hệ giữa hai trụ chấm điểm nguyên: nền 2; liền kề +2, cách một trụ +1, xa nhất 0 (khoảng cách trụ); can có căn trong chi/tàng can +1; được lệnh tháng +1, bị tháng khắc -1; chạm chủ vị ngày/giờ +1; đảng hỗ trợ tối đa +2; bị quan hệ khác giải -1. Quan hệ: Chế = can khắc can; Hợp = can hợp + chi lục hợp; Xung = chi lục xung. Tổng luc_che/luc_hop/luc_xung; che_sach = quan hệ chế mạnh nhất trừ số hợp chạm vào nó.

Trọng số khởi đầu là quy ước định lượng của đề này, không phải thang sách cho sẵn — sách chỉ nói chế sạch/không sạch, hợp giải, chủ–tân, lệnh tháng quyết lực mà không cho số (J0009 MT3). Hiệu chỉnh duy nhất được phép là chọn ngưỡng trên train; kết quả ở TY_LE.md: luật khóa luc_hop >= 16, train precision 80,0% (bắn 5), test precision 100% nhưng chỉ bắn 3/44, Wilson 95% [43,9%; 100%], p = 0,0967 — không đạt tiêu chí ≥ 70% đã đăng ký vì coverage, cận Wilson và p đều không qua.
