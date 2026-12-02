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
| Thuật ngữ đủ ba thành phần | | |
| Người duyệt đúng tầng | | |
| Catalog có owner nghiệp vụ | | |
| Lineage và lỗi | | |
| Hợp đồng kiểm tra được | | |
| Tổng | 0/100 | |
