# Lineage · Doanh thu theo kênh

> Ví dụ hư cấu ở CaseCo. Owner của lineage này là owner của bảng doanh thu theo kênh (ghi trong `README.md`). Vẽ tay ở Lab 3, rồi so với `lineage-tu-dong.md` do `scripts/lineage.py --ghi` sinh ra.

Mọi tên trong sơ đồ phải có một dòng trong catalog (`README.md`).

```mermaid
flowchart LR
    su_kien_ung_dung -.-> chuyen_di
    chuyen_di --> stg_chuyen_di
    thanh_toan --> stg_thanh_toan
    stg_chuyen_di --> doanh_thu_theo_kenh
    stg_thanh_toan --> doanh_thu_theo_kenh
    doanh_thu_theo_kenh --> dashboard_doanh_thu
    dashboard_doanh_thu --> phan_bo_ngan_sach
```

| Bước | Bộ dữ liệu | Phép biến đổi | Có thể làm đổi con số? | Đổi thì ai phải được báo |
| --- | --- | --- | --- | --- |
| 1 | su_kien_ung_dung | Ghi sự kiện đặt, nhận, kết thúc, hủy chuyến | Không trực tiếp | Trưởng khối Vận hành, Steward dữ liệu chuyến đi, Trưởng khối Tài chính, Trưởng Marketing, Giám đốc điều hành |
| 2 | chuyen_di | Gộp sự kiện thành một dòng mỗi chuyến, gắn giá cước và kênh (**ngoài SQL**: do ứng dụng đặt xe tạo, `lineage.py` không thấy bước này) | Có — lọc trang_thai và ket_thuc_luc | Trưởng khối Vận hành, Steward dữ liệu chuyến đi, Trưởng khối Tài chính, Trưởng Marketing, Giám đốc điều hành |
| 3 | thanh_toan | Số tiền thu thật, kênh bán, đơn vị tiền | Có — don_vi khác VND làm sai tổng | Trưởng khối Tài chính, Steward dữ liệu doanh thu, Trưởng Marketing, Giám đốc điều hành |
| 4 | stg_chuyen_di | Lọc giữ chuyến hoàn thành (`trang_thai = 'hoan_thanh'`) | Có — điều kiện lọc xác định "chuyến hoàn thành" | Trưởng khối Vận hành, Steward dữ liệu chuyến đi, Trưởng khối Tài chính, Trưởng Marketing, Giám đốc điều hành |
| 5 | stg_thanh_toan | Lọc giữ thanh toán thành công | Có — điều kiện lọc xác định thanh toán nào được tính | Trưởng khối Tài chính, Steward dữ liệu doanh thu, Trưởng Marketing, Giám đốc điều hành |
| 6 | doanh_thu_theo_kenh | Ghép chuyến với thanh toán, `SUM(so_tien)` theo kênh và ngày | **Có — bước này không quy đổi don_vi; đây là nơi lỗi đơn vị tiền phát sinh** | Trưởng khối Tài chính, Steward dữ liệu doanh thu, Trưởng Marketing, Giám đốc điều hành |
| 7 | dashboard_doanh_thu | Cộng theo tuần, tính % thay đổi so tuần trước | Có — phép tính % có thể khuếch đại lỗi từ bước 6 | Trưởng khối Tài chính, Steward dữ liệu doanh thu, Trưởng Marketing, Giám đốc điều hành |
| 8 | phan_bo_ngan_sach | Tính tỷ lệ ngân sách Marketing theo doanh thu từng kênh | Có — doanh thu sai ở bước 6 kéo tỷ lệ ngân sách sai | Trưởng Marketing, Steward dữ liệu doanh thu |

## Phân tích tác động

Nếu `thanh_toan` đổi, theo lineage của nhóm, các bộ dữ liệu bị ảnh hưởng: **stg_thanh_toan**, **doanh_thu_theo_kenh**, **dashboard_doanh_thu**, **phan_bo_ngan_sach**.

Người phải được báo trước: Trưởng khối Tài chính, Steward dữ liệu doanh thu, Trưởng Marketing, Giám đốc điều hành.

## Kết quả của mảng kỹ thuật

- `python3 scripts/chay_pipeline.py`: hai kênh giảm ~18% — doanh_nghiep −18,4% (tuần 16/11) và doi_tac −18,9% (tuần 23/11).
- `python3 scripts/lineage.py --tac-dong thanh_toan`: 4 bảng bị ảnh hưởng — stg_thanh_toan, doanh_thu_theo_kenh, dashboard_doanh_thu, phan_bo_ngan_sach.
- Lỗi dữ liệu: doi_tac −18,9% tuần 2026-11-23. Bằng chứng: `SELECT don_vi, COUNT(*) FROM thanh_toan GROUP BY don_vi` trả về 67 dòng `nghin_VND`; bước `03_doanh_thu_theo_kenh.sql` cộng `SUM(so_tien)` không quy đổi đơn vị.
- Dao động thật: doanh_nghiep −18,4% tuần 16/11 — không có bất thường don_vi.

## So với lineage tự động

- Công cụ `lineage.py` đọc SQL nên không thấy cạnh `su_kien_ung_dung → chuyen_di`: bảng `chuyen_di` được tạo bởi đội ứng dụng bên ngoài pipeline SQL, không có file `.sql` nào trong `du-lieu/sql/` ghi cạnh đó. Lineage vẽ tay thêm cạnh này vì nhóm biết từ Phụ lục 3 của ca học; công cụ chỉ thấy những bước trong SQL.
