# Data contract · Bảng dữ liệu chuyến đi (`chuyen_di`)

> Ví dụ hư cấu ở CaseCo. Hợp đồng giữa bên tạo dữ liệu và các bên dùng. Thay đổi hợp đồng là một quyết định: ghi vào `capstone/quyet-dinh/`.

**Bên tạo (owner):** Trưởng khối Vận hành
**Custodian:** Data Engineering
**Phiên bản:** 1.0
**Ngày hiệu lực:** 2026-12-02

## Schema và ý nghĩa

| Trường | Kiểu | Bắt buộc | Ý nghĩa |
| --- | --- | --- | --- |
| chuyen_id | văn bản | Có | Mã chuyến, duy nhất |
| hanh_khach_id | văn bản | Có | Mã hành khách |
| tai_xe_id | văn bản | | Mã tài xế; trống nếu hủy trước khi có tài xế nhận |
| kenh | văn bản | Có | ung_dung, doi_tac hoặc doanh_nghiep |
| doi_tac_id | văn bản | | Mã đối tác khi kenh là doi_tac |
| trang_thai | văn bản | Có | hoan_thanh hoặc huy |
| dat_luc | thời điểm | Có | Lúc khách đặt, giờ Việt Nam |
| ket_thuc_luc | thời điểm | | Lúc tài xế bấm kết thúc chuyến |
| gia_cuoc_vnd | số nguyên | | Giá cước khách phải trả cho chuyến, tính bằng đồng Việt Nam (VND), số nguyên. Chuyến hoàn thành bắt buộc có giá trị và phải lớn hơn 0. Chuyến hủy để trống, không ghi 0. Đây là CDE của bảng: là mốc để đối chiếu với so_tien trong thanh_toan khi tính doanh thu. |

## Chất lượng

| Quy tắc | Ngưỡng | Đo bằng | Vì sao chọn ngưỡng này |
| --- | --- | --- | --- |
| gia_cuoc_vnd của chuyến hoàn thành phải lớn hơn 0 (không âm, không bằng 0) | 100% | Mỗi ngày: `SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND gia_cuoc_vnd <= 0` phải = 0 | Giá bằng 0 hoặc âm làm sai tổng doanh thu và không có trường hợp hợp lệ nào. Hiện đo được 0/5.083 vi phạm, nên 100% đạt được. |
| Chuyến hoàn thành có gia_cuoc_vnd | ≥ 99,5% | Mỗi ngày: tỷ lệ dòng trang_thai='hoan_thanh' có gia_cuoc_vnd không null | Hiện đo được 100% (5.083/5.083). 99,5% tương đương tối đa khoảng 25 chuyến thiếu giá trên 5.083 chuyến, chừa chỗ cho chậm đồng bộ. Thấp hơn thì coi là mất dữ liệu và phải báo. |
| kenh thuộc danh sách cho phép (ung_dung, doi_tac, doanh_nghiep) | 100% | Mỗi ngày: `SELECT COUNT(*) FROM chuyen_di WHERE kenh NOT IN ('ung_dung','doi_tac','doanh_nghiep')` phải = 0 | kenh là khóa gom nhóm ở bước 03, 04 và chia ngân sách ở bước 05. Một giá trị lạ sẽ tạo ra "kênh ma" nhận ngân sách. Hiện chỉ có đúng 3 giá trị. |

## Thay đổi

**Báo trước (ngày):** 14
**Báo qua:** Issue GitHub có nhãn `hop-dong`, gắn tên cả 4 người nhận ở bảng "Bên dùng"; đồng thời gửi email riêng cho 4 người đó.
**Ai duyệt thay đổi:** Chủ tịch Hội đồng Dữ liệu

## Bên dùng

| Bên dùng | Dùng vào việc gì | Người nhận thông báo |
| --- | --- | --- |
| Khối Tài chính | Tính doanh thu, đối soát thanh toán, báo cáo tài chính | Trưởng khối Tài chính |
| Khối Vận hành | Theo dõi số chuyến hoàn thành, hiệu suất tài xế | Steward dữ liệu chuyến đi |
| Marketing | Phân tích doanh thu theo kênh để phân bổ ngân sách | Trưởng Marketing |
| Nhóm Phân tích kinh doanh | Chạy pipeline doanh thu, xây dashboard ban điều hành | Trưởng nhóm Phân tích kinh doanh |
