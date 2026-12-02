# Thuật ngữ nghiệp vụ

> Ví dụ hư cấu ở CaseCo. Owner của file này: steward dữ liệu. Bắt đầu dùng từ Ngày 3.

Một định nghĩa dùng được phải nói rõ **sự kiện**, **khoảng thời gian** và **hệ thống nguồn**. Thuật ngữ dùng chung cho nhiều khối do hội đồng dữ liệu duyệt: ghi chức danh người ký, không ghi "hội đồng".

Kiểm tra tự động báo lỗi khi một dòng đã có định nghĩa mà thiếu sự kiện, khoảng thời gian, hệ thống nguồn, steward hoặc người duyệt.

| Thuật ngữ | Định nghĩa | Sự kiện | Khoảng thời gian | Hệ thống nguồn | Không tính | Steward | Người duyệt | Phiên bản | Ngày hiệu lực |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Chuyến hoàn thành | Số chuyến trong bảng `chuyen_di` có trạng thái `hoan_thanh` và thời điểm kết thúc chuyến nằm trong kỳ 02–29/11/2026 của bài lab. | Tài xế bấm kết thúc chuyến; hệ thống ghi `trang_thai = 'hoan_thanh'` | Theo `ket_thuc_luc`, từ đầu ngày 02/11 đến hết ngày 29/11/2026; SQL dùng cận trên loại trừ là 30/11/2026 | `chuyen_di` | Chuyến hủy, chuyến chưa có thời điểm kết thúc hoặc kết thúc ngoài kỳ | Steward dữ liệu chuyến đi | Chủ tịch Hội đồng Dữ liệu | 1.0 | 2026-12-02 |
| Doanh thu theo kênh | Tổng `so_tien` của các khoản thanh toán thành công ghép được với chuyến hoàn thành, cộng theo kênh và ngày kết thúc chuyến trong bảng `doanh_thu_theo_kenh`. | Ghép thanh toán thành công với chuyến hoàn thành theo `chuyen_id`, rồi cộng `so_tien` | Theo ngày của `ket_thuc_luc`; dashboard tổng hợp theo tuần bắt đầu thứ Hai | `doanh_thu_theo_kenh`, từ `stg_chuyen_di` LEFT JOIN `stg_thanh_toan` theo `chuyen_id` | Khoản thanh toán chưa thành công hoặc không ghép được với chuyến hoàn thành. Pipeline hiện chưa lọc hoàn tiền và chưa quy đổi hoặc loại khoản khác VND dù cột đầu ra tên là `doanh_thu_vnd`. | Steward dữ liệu doanh thu | Chủ tịch Hội đồng Dữ liệu | 1.0 | 2026-12-02 |
