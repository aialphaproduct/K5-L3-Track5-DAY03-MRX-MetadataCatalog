# Thuật ngữ nghiệp vụ

> Ví dụ hư cấu ở CaseCo. Owner của file này: steward dữ liệu. Bắt đầu dùng từ Ngày 3.

Một định nghĩa dùng được phải nói rõ **sự kiện**, **khoảng thời gian** và **hệ thống nguồn**. Thuật ngữ dùng chung cho nhiều khối do hội đồng dữ liệu duyệt: ghi chức danh người ký, không ghi "hội đồng".

Kiểm tra tự động báo lỗi khi một dòng đã có định nghĩa mà thiếu sự kiện, khoảng thời gian, hệ thống nguồn, steward hoặc người duyệt.

| Thuật ngữ | Định nghĩa | Sự kiện | Khoảng thời gian | Hệ thống nguồn | Không tính | Steward | Người duyệt | Phiên bản | Ngày hiệu lực |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Chuyến hoàn thành | [AI, chưa duyệt] Chuyến đi được tính là hoàn thành khi tài xế bấm kết thúc chuyến trong ứng dụng và bảng chuyen_di ghi nhận trang_thai = 'hoan_thanh'. | Tài xế bấm kết thúc chuyến; hệ thống ghi trang_thai = 'hoan_thanh' | Tính theo ket_thuc_luc; cửa sổ báo cáo do từng khối tự xác định | chuyen_di | Chuyến bị hủy (trang_thai = 'huy'); chuyến chưa có ket_thuc_luc | [AI, chưa duyệt] Steward dữ liệu chuyến đi | [AI, chưa duyệt] Trưởng khối Vận hành | 1.0 | 2026-12-02 |
| Doanh thu theo kênh | [AI, chưa duyệt] Tổng số tiền thanh toán thành công từ các chuyến hoàn thành, tính bằng VND, cộng theo kênh bán (ung_dung, doi_tac, doanh_nghiep) và theo ngày kết thúc chuyến. | Thanh toán thành công được ghép với chuyến hoàn thành; cộng so_tien theo kenh và ngay | Tính theo ket_thuc_luc của chuyến; tổng hợp theo tuần trên dashboard | doanh_thu_theo_kenh (từ stg_chuyen_di JOIN stg_thanh_toan) | Thanh toán hoàn tiền (hoan_tien_luc không null trong vòng 7 ngày); đơn vị tiền khác VND | [AI, chưa duyệt] Steward dữ liệu doanh thu | [AI, chưa duyệt] Trưởng nhóm Phân tích kinh doanh | 1.0 | 2026-12-02 |
