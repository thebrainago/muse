# J0107 — Thông tin nguồn

## 1. Đề bài và khung quy tắc

- Đề bài: jobs/J0107_muse02.md trong muse-inbox @ 3eb93be.
- Khung luận: 16 quy tắc Manh Phái trong đề bài và quy trình J0009 (runs/muse02/J0009/QUY_TRINH_LUAN.md). Bộ ca nền: J0005–J0008, J0024–J0026, J0009, J0084, J0085.

## 2. Bộ câu hỏi nhị phân (đăng ký trước)

- Q1 HON_NHAN_SOM: cưới lần đầu trước 30 tuổi tròn; chưa từng cưới = KHONG.
- Q2 LY_HON: từng ly hôn/hủy hôn pháp lý ít nhất một lần; góa không tính; chưa từng cưới = KHONG.
- Q3 CHA_MAT_SOM: cha ruột mất trước khi mệnh chủ tròn 20 tuổi.
- Q4 ME_MAT_SOM: mẹ ruột mất trước khi mệnh chủ tròn 20 tuổi.
- Q5 MAT_TRUOC_60: mất trước 60 tuổi tròn.
- Q6 THO_80: thọ từ 80 tuổi tròn.
- Q7 LANH_DAO_QUOC_GIA: từng là nguyên thủ, đứng đầu chính phủ, hoặc lãnh đạo tối cao đảng cầm quyền/tổ chức chính trị cấp quốc gia.
- Q8 NGHE_VAN_HOA_KHOA_HOC: sự nghiệp chính thuộc văn hóa–nghệ thuật–khoa học–học thuật–truyền thông thay vì chính trị/quân sự/kinh doanh thuần túy, phân loại theo nghề chiếm phần lớn sự nghiệp và danh tiếng chính.

## 3. Nguồn ngày/giờ sinh

URL đầy đủ trong NHAN_VAT.csv. Phân tầng giờ: (a) giấy khai sinh/hồ sơ đương thời — NV15, NV18 (sổ đăng ký, nhưng giờ mặt trời địa phương sát biên nên xếp nhóm chưa chắc), NV24, NV04, NV09, NV17, NV22, NV11, NV16, NV14, NV13, NV23, NV08 (sổ hộ tịch, 11:00 đầu giờ Ngọ nên xếp chưa chắc); (b) ghi chép gia đình/thư đương thời — NV02, NV01, NV03, NV05, NV12, NV19, NV20 (có giờ cạnh tranh), NV21 (biên giờ), NV07 (biên giờ), NV10 (sát nửa đêm); (d) không rõ — NV06. Astro-Databank/Rodden chỉ dùng phân tầng giờ, ghi nhãn nguồn chiêm tinh; sự kiện đời lấy từ Britannica, Wikipedia kèm nguồn dẫn, trang chính phủ/bảo tàng/thư viện tổng thống (FDR Library, Nixon Library), Anne Frank House, Dalí Museum và nguồn chuyên môn từng ca trong CHAM_DIEM.md.

## 4. Công cụ và quy ước

- Lập lá số bằng lunar_python, sect=1 (đổi ngày 23:00), năm từ Lập Xuân, tháng theo tiết khí, đại vận theo âm dương năm can + giới.
- Giờ sinh dùng giờ đồng hồ ghi trong nguồn (LMT/giờ pháp định/múi giờ ghi kèm trong NHAN_VAT.csv); ca biên khung giờ chi xếp nhóm chưa chắc và luận 3 trụ.
- Mã nhân vật NV01–NV24 gán theo thứ tự xáo trộn seed 20261216 để giảm suy đoán danh tính khi luận mù.
- Thống kê: script tính tỷ lệ nền max(p,1−p), kiểm định nhị thức một phía, hoán vị vector nhận định giữa các nhân vật 1000 lần seed 20261216.

## 5. Quy trình chống thiên lệch

Ba nhóm kiểm chứng dữ liệu sinh (chỉ dữ kiện sinh + năm mất), ba người luận đoán mù nhận lá số ẩn danh (cam kết không tra tiểu sử ghi trong file luận đoán), đăng ký 192 nhận định vào NHAN_DINH_TRUOC.csv và ghi mã băm lúc 2026-12-16 01:52 +07 trước khi chấm, ba người chấm độc lập đối chiếu tiểu sử có URL. Nhận định không sửa sau đăng ký.
