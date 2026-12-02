# TEAM · Track 5 · Day 03

- **Tên nhóm:** MRX
- **Lớp:** AI20K Track 5

## Thành viên và mảng trong Lab 3

Điền một dòng cho mỗi thành viên. Lab chia hai mảng: **nghiệp vụ** (thuật ngữ, catalog, golden record, hợp đồng) và **kỹ thuật** (chạy pipeline, lineage tự động, tìm lỗi). Một người làm quan sát viên giữ phiếu chấm.

| STT | Tên GitHub | Họ và tên (bản riêng) | MSSV (bản riêng) | Mảng trong lab | Phần việc phụ trách |
|---:|---|---|---|---|---|
| 1 | @aialphaproduct | Lưu Thanh Mỹ | 2A202603532 | Kỹ thuật | Chạy pipeline, lineage tự động, tìm lỗi dữ liệu |
| 2 | @hann1holic | Lê Huy Anh | 2A202603786 | Nghiệp vụ | Thuật ngữ, catalog, hợp đồng |
| 3 | @Thanhnt-da | Nguyễn Trường Thành | 2A202603512 | Nghiệp vụ | Golden record, lineage vẽ tay |
| 4 | @dungtran16042003-afk | Nguyễn Tấn Dũng | 2A202603734 | Nghiệp vụ | Quan sát viên, phiếu chấm, demo |

## Vai trong ba ca

Vai đổi sau mỗi ca: **dẫn** (giữ nhịp, giữ câu hỏi), **ghi** (điền file kiểm tra nhanh), **trình bày** (nói thay nhóm), **phản biện** (tìm chỗ yếu trong lập luận).

| Ca | Dẫn | Ghi | Trình bày | Phản biện |
|---|---|---|---|---|
| Ca 1 · PHE | @hann1holic | @Thanhnt-da | @dungtran16042003-afk | @aialphaproduct |
| Ca 2 · Citigroup | @Thanhnt-da | @dungtran16042003-afk | @aialphaproduct | @hann1holic |
| Ca 3 · Target Canada | @dungtran16042003-afk | @aialphaproduct | @hann1holic | @Thanhnt-da |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được. Bài viết cá nhân nộp riêng trên LMS.

### @aialphaproduct

- **Phần tôi đã đóng góp**
- **Điều tôi học được**

### @hann1holic

- **Phần tôi đã đóng góp** — Tôi chuẩn bị lời trình bày phần Tổng quan và Tình huống của ca Citigroup, đồng thời chuẩn bị câu hỏi phản biện về việc xác định báo cáo nào thực sự bị ảnh hưởng khi dữ liệu nguồn có lỗi.
- **Điều tôi học được** — Lineage giúp tôi khoanh vùng các báo cáo cần rà soát. Để biết số liệu cuối có sai, tôi cần đối chiếu các bản ghi bị lỗi với kỳ báo cáo, bộ lọc và cách tính của từng báo cáo.

### @Thanhnt-da

- **Phần tôi đã đóng góp** — (1) Catalog (issue #3): rà 11 dòng, đổi owner của 6 bộ dữ liệu từ tên đội/hệ thống sang chức danh nghiệp vụ theo ý nghĩa dữ liệu (Vận hành cho dữ liệu chuyến đi, Tài chính cho thanh toán đến dashboard doanh thu, Marketing cho phân bổ ngân sách), chỉnh steward của stg_chuyen_di cho khớp. (2) Lineage vẽ tay doanh thu theo kênh: cập nhật cột "ai phải được báo" cho 8 bước theo quy tắc owner + bên dùng + owner phía sau, đánh dấu bước su_kien_ung_dung → chuyen_di nằm ngoài SQL (lineage.py không thấy), điền người phải được báo trước khi thanh_toan đổi. (3) Golden record tài xế: chọn owner/steward, viết quy tắc chọn nguồn cho 4 trường (tài khoản nhận tiền phải qua khớp tên và OTP) và quy tắc gộp mã -B.
- **Điều tôi học được** — Người mà quản lý bảng sẽ là owner của dữ liệu liên kết đến bảng đó, và là người định nghĩa khái niệm đó, những người quản lý hoặc tiếp theo trong linage sử dụng bảng đó là người được thông báo khi có thay đổi. Những thông tin quan trọng liên quan đến tiền: như STK, cần phải chắc và có những phương pháp kiểm tra 2 factor, OTP để tránh chuyển tiền nhầm, không sửa được.

### @dungtran16042003-afk

- **Phần tôi đã đóng góp** — Tôi trình bày Ca 1, ghi Ca 2 vào `ngay-03/ca-2-lineage.md` và dẫn Ca 3. Tôi chốt hợp đồng `chuyen_di` (owner, ý nghĩa `gia_cuoc_vnd`, ba quy tắc chất lượng có ngưỡng là số, kênh báo và người duyệt thay đổi), đồng thời làm quan sát viên: chấm phiếu theo năm tiêu chí và chỉ ra hai chỗ còn thiếu bằng chứng ở thuật ngữ và lineage.
- **Điều tôi học được** — Hợp đồng của một bảng không chặn được lỗi phát sinh ở bảng khác: lỗi 18% nằm ở `thanh_toan.don_vi`, còn `chuyen_di` đúng 100%, nên mỗi bảng cần hợp đồng riêng. Khi kết luận một mức giảm là dao động thật, tôi cần bằng chứng khẳng định (số chuyến giảm cùng chiều) chứ không chỉ nói "không thấy lỗi".

Fork của bài lab hiển thị công khai. Dùng tên GitHub và để trống hai cột họ tên, MSSV trong bản đẩy lên fork. Nếu lớp cần các thông tin này, điền vào bản riêng và gửi qua kênh do giảng viên chỉ định.
