# Data contract · Bảng dữ liệu chuyến đi (`chuyen_di`)

> Ví dụ hư cấu ở CaseCo. Hợp đồng giữa bên tạo dữ liệu và các bên dùng. Thay đổi hợp đồng là một quyết định: ghi vào `capstone/quyet-dinh/`.

**Bên tạo (owner):** [AI, chưa duyệt] Trưởng đội ứng dụng đặt xe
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
| gia_cuoc_vnd | số nguyên | | [AI, chưa duyệt] Giá cước khách phải trả, tính bằng đồng Việt Nam (VND), số nguyên dương, đã bao gồm phụ phí nhưng chưa trừ khuyến mãi. Đây là CDE quan trọng nhất: sai đơn vị ở trường này gây ra lỗi doanh thu 18% trong ca học. |

## Chất lượng

| Quy tắc | Ngưỡng | Đo bằng |
| --- | --- | --- |
| gia_cuoc_vnd không âm | 100% | Truy vấn đếm mỗi ngày: `SELECT COUNT(*) FROM chuyen_di WHERE gia_cuoc_vnd < 0` phải = 0 |
| Chuyến hoàn thành có gia_cuoc_vnd | ≥ 99,5% | Truy vấn đếm mỗi ngày: tỷ lệ dòng trang_thai='hoan_thanh' có gia_cuoc_vnd không null |
| kenh thuộc danh sách cho phép | 100% | Truy vấn đếm mỗi ngày: `SELECT COUNT(*) FROM chuyen_di WHERE kenh NOT IN ('ung_dung','doi_tac','doanh_nghiep')` phải = 0 |

## Thay đổi

**Báo trước (ngày):** 14
**Báo qua:** Issue GitHub có nhãn `hop-dong` + email nhóm Phân tích kinh doanh
**Ai duyệt thay đổi:** [AI, chưa duyệt] Trưởng đội ứng dụng đặt xe

## Bên dùng

| Bên dùng | Dùng vào việc gì | Người nhận thông báo |
| --- | --- | --- |
| Khối Tài chính | Tính doanh thu, đối soát thanh toán, báo cáo tài chính | [AI, chưa duyệt] Steward dữ liệu doanh thu |
| Khối Vận hành | Theo dõi số chuyến hoàn thành, hiệu suất tài xế | [AI, chưa duyệt] Steward dữ liệu chuyến đi |
| Marketing | Phân tích doanh thu theo kênh để phân bổ ngân sách | [AI, chưa duyệt] Trưởng Marketing |
| Nhóm Phân tích kinh doanh | Chạy pipeline doanh thu, xây dashboard ban điều hành | [AI, chưa duyệt] Steward dữ liệu doanh thu |
