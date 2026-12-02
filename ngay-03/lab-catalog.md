# Lab 3 · Catalog và lineage cho CaseCo

> Ví dụ hư cấu ở CaseCo. Ghi chép của nhóm trong giờ lab, xuất từ trang lab-ngay-3.html.

**Nhóm:** MRX (ví dụ 3)
**Ngày:** 2026-12-02

## Phân công

| Mảng | Người làm |
| --- | --- |
| Nghiệp vụ: thuật ngữ, catalog, golden record | @hann1holic, @Thanhnt-da, @dungtran16042003-afk |
| Kỹ thuật: chạy pipeline, lineage tự động, tìm lỗi | @aialphaproduct |

## Câu hỏi kỹ thuật

1. Kênh nào có một tuần giảm khoảng 18%? Có mấy kênh như vậy?
   - Có hai kênh: **doanh_nghiep** giảm −18,4% (tuần 2026-11-16 so với tuần trước) và **doi_tac** giảm −18,9% (tuần 2026-11-23 so với tuần trước).

2. Nếu `thanh_toan` đổi, những bảng nào phía sau bị ảnh hưởng?
   - Theo `python3 scripts/lineage.py --tac-dong thanh_toan`: **stg_thanh_toan**, **doanh_thu_theo_kenh**, **dashboard_doanh_thu**, **phan_bo_ngan_sach** (4 bảng).

3. Mức giảm nào là lỗi dữ liệu, mức nào là dao động thật? Bằng chứng:
   - **doi_tac −18,9% tuần 2026-11-23 là lỗi dữ liệu.** Bằng chứng: `SELECT don_vi, COUNT(*) FROM thanh_toan GROUP BY don_vi` cho thấy 67 giao dịch dùng `don_vi = 'nghin_VND'` thay vì `'VND'`; bước `03_doanh_thu_theo_kenh.sql` cộng `SUM(t.so_tien)` không quy đổi đơn vị, làm doanh thu doi_tac tuần đó thấp giả. **doanh_nghiep −18,4% tuần 2026-11-16 là dao động thật**: không có bất thường `don_vi`, đơn vị đều là `VND`.

4. Ba định nghĩa "chuyến hoàn thành" cho ba con số nào?
   - **Định nghĩa A — Vận hành (5.083):** tài xế bấm kết thúc chuyến, nguồn bảng `chuyen_di`, cửa sổ 2/11–29/11/2026.
   - **Định nghĩa B — Tài chính (4.894):** thanh toán thành công, trừ hoàn tiền trong 7 ngày, nguồn bảng `thanh_toan`, cửa sổ 2/11–29/11/2026.
   - **Định nghĩa C — Marketing (5.247):** lượt đặt không bị hủy trong 2 phút đầu, nguồn nhật ký `su_kien_ung_dung`, cửa sổ 2/11–29/11/2026.

## Phiếu chấm của quan sát viên

| Tiêu chí | Điểm | Ghi chú |
| --- | --- | --- |
| Thuật ngữ đủ ba thành phần | 20 | Cả hai thuật ngữ đủ sự kiện, khoảng thời gian (mốc + cửa sổ 02–29/11/2026, tuần 00:00 thứ Hai–23:59 Chủ nhật) và hệ thống nguồn. |
| Người duyệt đúng tầng | 20 | Một chức danh "Chủ tịch Hội đồng Dữ liệu", đúng tầng cho thuật ngữ nhiều khối dùng (handout 03 mục 3). |
| Catalog có owner nghiệp vụ | 20 | 11/11 dòng có owner là chức danh nghiệp vụ; steward và custodian tách riêng. |
| Lineage và lỗi | 20 | 7 cạnh đều truy được về SQL 01–05 hoặc Phụ lục 3; có truy vấn và số liệu chứng minh doi_tac là lỗi, doanh_nghiep là thật. |
| Hợp đồng kiểm tra được | 20 | Đủ 3/3: đơn vị VND, ngưỡng là số (100%, ≥99,5%, 100%), báo trước 14 ngày. |
| Tổng | 100/100 | |
