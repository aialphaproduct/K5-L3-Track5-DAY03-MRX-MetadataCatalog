# Catalog dữ liệu CaseCo

> Ví dụ hư cấu ở CaseCo. Owner của file này: steward dữ liệu. Bắt đầu ở Lab 3 (Ngày 3), cập nhật suốt khóa.

Catalog trả lời: có dữ liệu gì, ở đâu, của ai, nghĩa là gì. Lineage nằm ở các file `lineage-*.md` cùng thư mục.

Quy tắc, kiểm tra tự động sẽ báo lỗi nếu sai:

- Owner là **một chức danh**, không phải một đơn vị. IT và Data Engineering là custodian, không làm owner.
- Cột "Dữ liệu cá nhân" ghi **Có** hoặc **Không**.
- Mỗi bộ dữ liệu xuất hiện trong một sơ đồ lineage phải có một dòng ở đây.
- Mô tả do AI viết mà chưa ai duyệt: mở đầu bằng `[AI, chưa duyệt]`. Dòng đó chưa được tính là đã có mô tả.

| Bộ dữ liệu | Mô tả | Owner | Steward | Custodian | Dữ liệu cá nhân | CDE | Nguồn tạo ra |
| --- | --- | --- | --- | --- | --- | --- | --- |
| su_kien_ung_dung | [AI, chưa duyệt] Nhật ký sự kiện thời gian thực từ ứng dụng đặt xe: mỗi hành động của hành khách và tài xế (đặt, nhận, đón, kết thúc, hủy) tạo ra một dòng. | [AI, chưa duyệt] Trưởng đội ứng dụng đặt xe | [AI, chưa duyệt] Steward dữ liệu chuyến đi | Data Engineering | Có | hanh_khach_id, tai_xe_id, loai_su_kien, thoi_diem | Ứng dụng đặt xe |
| chuyen_di | [AI, chưa duyệt] Bảng tổng hợp mỗi chuyến một dòng: gộp từ nhật ký sự kiện, gắn giá cước, kênh bán và trạng thái cuối. | [AI, chưa duyệt] Trưởng đội ứng dụng đặt xe | [AI, chưa duyệt] Steward dữ liệu chuyến đi | Data Engineering | Có | gia_cuoc_vnd, kenh, trang_thai, ket_thuc_luc | Ứng dụng đặt xe |
| thanh_toan | [AI, chưa duyệt] Bảng giao dịch thanh toán từ hệ thống thanh toán: số tiền thu thực tế, kênh, trạng thái, thông tin hoàn tiền và đơn vị tiền. | [AI, chưa duyệt] Trưởng khối Tài chính | [AI, chưa duyệt] Steward dữ liệu doanh thu | Data Engineering | Có | so_tien, don_vi, trang_thai, hoan_tien_luc | Hệ thống thanh toán |
| stg_chuyen_di | [AI, chưa duyệt] Tập con của chuyen_di chỉ giữ chuyến hoàn thành (trang_thai = 'hoan_thanh'), dùng làm đầu vào cho bảng doanh thu. | [AI, chưa duyệt] Trưởng nhóm Phân tích kinh doanh | [AI, chưa duyệt] Steward dữ liệu doanh thu | Data Engineering | Có | gia_cuoc_vnd, kenh, ket_thuc_luc | du-lieu/sql/01_stg_chuyen_di.sql |
| stg_thanh_toan | [AI, chưa duyệt] Tập con của thanh_toan chỉ giữ thanh toán thành công (trang_thai = 'thanh_cong'), dùng để ghép với chuyến khi tính doanh thu. | [AI, chưa duyệt] Trưởng nhóm Phân tích kinh doanh | [AI, chưa duyệt] Steward dữ liệu doanh thu | Data Engineering | Không | so_tien, don_vi, chuyen_id | du-lieu/sql/02_stg_thanh_toan.sql |
| doanh_thu_theo_kenh | [AI, chưa duyệt] Doanh thu mỗi ngày mỗi kênh: ghép chuyến hoàn thành với thanh toán thành công, cộng so_tien theo kenh và ngay. Đây là bước xảy ra lỗi đơn vị tiền (don_vi = 'nghin_VND' không được quy đổi). | [AI, chưa duyệt] Trưởng nhóm Phân tích kinh doanh | [AI, chưa duyệt] Steward dữ liệu doanh thu | Data Engineering | Không | so_chuyen, doanh_thu_vnd, kenh, ngay | du-lieu/sql/03_doanh_thu_theo_kenh.sql |
| dashboard_doanh_thu | [AI, chưa duyệt] Dashboard doanh thu theo tuần: cộng doanh_thu_theo_kenh theo 7 ngày, tính phần trăm thay đổi so tuần trước. Ban điều hành và Marketing đọc bảng này để ra quyết định. | [AI, chưa duyệt] Trưởng nhóm Phân tích kinh doanh | [AI, chưa duyệt] Steward dữ liệu doanh thu | Data Engineering | Không | doanh_thu_vnd, thay_doi_pct, tuan_bat_dau, kenh | du-lieu/sql/04_dashboard_doanh_thu.sql |
| phan_bo_ngan_sach | [AI, chưa duyệt] Tỷ lệ phân bổ ngân sách Marketing cho tuần tới, tính từ doanh thu tuần cuối mỗi kênh. Con số sai ở dashboard kéo tỷ lệ ngân sách sai theo. | [AI, chưa duyệt] Trưởng Marketing | [AI, chưa duyệt] Steward dữ liệu doanh thu | Data Engineering | Không | ty_le_ngan_sach_pct, doanh_thu_vnd, kenh | du-lieu/sql/05_phan_bo_ngan_sach.sql |
| tai_xe_ung_dung | [AI, chưa duyệt] Hồ sơ tài xế từ ứng dụng: tên, số điện thoại, biển số xe do tài xế tự cập nhật. | [AI, chưa duyệt] Trưởng nhóm Quản lý tài xế | [AI, chưa duyệt] Steward dữ liệu tài xế | Data Engineering | Có | ho_ten, so_dien_thoai, bien_so | Ứng dụng tài xế |
| tai_xe_ho_so | [AI, chưa duyệt] Hồ sơ giấy tờ tài xế do nhóm Quản lý tài xế xác minh: tên pháp lý, biển số xe đã kiểm tra, số GPLX. | [AI, chưa duyệt] Trưởng nhóm Quản lý tài xế | [AI, chưa duyệt] Steward dữ liệu tài xế | Data Engineering | Có | ho_ten, bien_so, so_gplx | Nhóm Quản lý tài xế |
| tai_xe_thanh_toan | [AI, chưa duyệt] Thông tin tài khoản ngân hàng và số điện thoại tài xế từ hệ thống thanh toán, dùng để chuyển tiền. | [AI, chưa duyệt] Trưởng khối Tài chính | [AI, chưa duyệt] Steward dữ liệu tài xế | Data Engineering | Có | tai_khoan_nhan_tien, so_dien_thoai | Hệ thống thanh toán |

Cột CDE: ghi tên các cột là phần tử dữ liệu trọng yếu (sai thì ảnh hưởng lớn, hoặc vào báo cáo quan trọng), ví dụ `gia_cuoc_vnd`.
