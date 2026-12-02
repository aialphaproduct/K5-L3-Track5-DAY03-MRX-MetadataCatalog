# Lineage tự động · sinh từ SQL

> Ví dụ hư cấu ở CaseCo. File này do `python3 scripts/lineage.py --ghi` sinh ra từ `du-lieu/sql/0*.sql`. Đừng sửa tay: sửa SQL rồi chạy lại.

```mermaid
flowchart LR
    chuyen_di --> stg_chuyen_di
    thanh_toan --> stg_thanh_toan
    stg_chuyen_di --> doanh_thu_theo_kenh
    stg_thanh_toan --> doanh_thu_theo_kenh
    doanh_thu_theo_kenh --> dashboard_doanh_thu
    dashboard_doanh_thu --> phan_bo_ngan_sach
```

| Nguồn | Đích | Tìm thấy trong |
| --- | --- | --- |
| chuyen_di | stg_chuyen_di | `du-lieu/sql/01_stg_chuyen_di.sql` |
| thanh_toan | stg_thanh_toan | `du-lieu/sql/02_stg_thanh_toan.sql` |
| stg_chuyen_di | doanh_thu_theo_kenh | `du-lieu/sql/03_doanh_thu_theo_kenh.sql` |
| stg_thanh_toan | doanh_thu_theo_kenh | `du-lieu/sql/03_doanh_thu_theo_kenh.sql` |
| doanh_thu_theo_kenh | dashboard_doanh_thu | `du-lieu/sql/04_dashboard_doanh_thu.sql` |
| dashboard_doanh_thu | phan_bo_ngan_sach | `du-lieu/sql/05_phan_bo_ngan_sach.sql` |

## Đối chiếu với catalog

- Mọi bộ dữ liệu trong lineage đều đã có dòng trong catalog.

## So với lineage vẽ tay

Lineage tự động không có cạnh `su_kien_ung_dung → chuyen_di`. Bảng `chuyen_di` được tạo ngoài pipeline SQL (do đội ứng dụng đặt xe), nên không có file `.sql` nào trong `du-lieu/sql/` khai báo cạnh đó. Công cụ chỉ đọc SQL — bất kỳ bước nào xảy ra bên ngoài SQL đều vô hình với nó. Đây là lý do lineage tự động luôn thiếu những cạnh nguồn gốc nằm ở hệ thống upstream.
