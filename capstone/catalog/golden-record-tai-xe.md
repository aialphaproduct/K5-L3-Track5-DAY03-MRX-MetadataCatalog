# Golden record · Tài xế

> Ví dụ hư cấu ở CaseCo. Ba hệ thống cùng giữ thông tin tài xế: `tai_xe_ung_dung`, `tai_xe_ho_so`, `tai_xe_thanh_toan`. File này ghi quy tắc chọn nguồn (survivorship) cho từng trường.

**Owner của dữ liệu tài xế:** Trưởng nhóm Quản lý tài xế
**Steward:** Steward dữ liệu tài xế

| Trường | Nguồn ưu tiên 1 | Nguồn ưu tiên 2 | Khi hai nguồn mâu thuẫn |
| --- | --- | --- | --- |
| Họ tên | tai_xe_ho_so (đã kiểm với giấy tờ tùy thân) | tai_xe_ung_dung | So sánh sau khi bỏ dấu và chữ hoa; nếu vẫn khác thì giữ bản tai_xe_ho_so và steward gắn cờ bản ghi |
| Số điện thoại liên lạc | tai_xe_ung_dung (tài xế tự cập nhật) | tai_xe_thanh_toan | Gửi mã OTP tới cả hai số; giữ số tài xế xác nhận; trong lúc chờ, steward gắn cờ bản ghi |
| Biển số xe | tai_xe_ho_so (đã kiểm với giấy đăng ký xe) | tai_xe_ung_dung | Giữ bản tai_xe_ho_so; nếu ứng dụng có biển số khác, steward yêu cầu tài xế nộp giấy đăng ký xe mới, nhóm Quản lý tài xế xác minh; chưa xác minh thì giữ biển số cũ |
| Tài khoản nhận tiền | tai_xe_thanh_toan | tai_xe_ho_so (giấy tờ ngân hàng tài xế nộp) | Không đổi tự động. Mọi thay đổi phải qua hai bước: tên chủ tài khoản khớp họ tên đã xác minh, và tài xế xác nhận bằng mã OTP gửi tới số điện thoại đã xác nhận. Steward kiểm; tạm dừng chi trả vào tài khoản mới cho tới khi qua cả hai bước |

## Bản ghi trùng

Ứng dụng tài xế có các mã kết thúc bằng `-B`: cùng một người đăng ký hai lần. Quy tắc gộp của nhóm:

- **Nhận ra cùng một người:** họ tên (so sánh sau khi bỏ dấu), số điện thoại và biển số đều khớp.
- **Giữ mã nào:** giữ mã gốc (không có `-B`), vì mã này đã gắn với hồ sơ tài xế và hệ thống thanh toán.
- **Chuyến cũ:** chuyển các chuyến (nếu có) của mã `-B` sang mã gốc và lưu lại ghi chép mã cũ đã gộp vào mã nào; không xóa không dấu vết.
- **Ai duyệt:** Steward dữ liệu tài xế đề xuất gộp; Trưởng nhóm Quản lý tài xế duyệt.
