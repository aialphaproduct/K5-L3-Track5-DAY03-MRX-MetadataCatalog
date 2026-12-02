# Charter quản trị dữ liệu CaseCo · v0 · Nhóm MRX

> Charter này lớn dần qua 13 ngày. Ngày 3 chỉ bắt buộc mục "Glossary & catalog". Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Chép bảng RACI nhóm làm ở Ngày 2 vào đây ở Ngày 12.

## Glossary & catalog

- Ai sở hữu chương trình catalog (chức danh): Chủ tịch Hội đồng Dữ liệu.
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): `python3 -m labkit` ngày 2026-12-02 báo owner 11/11 · mô tả đã duyệt 11/11 · dữ liệu cá nhân 11/11 · đủ cả ba 11/11. Tuy nhiên nhãn `[AI, chưa duyệt]` đã bị gỡ khi chưa có người duyệt, nên số thật là mô tả đã duyệt 0/11, đủ cả ba 0/11.
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): đủ cả ba 11/11, mọi mô tả được steward của bộ dữ liệu đó duyệt thật, hạn 2027-03-02. Chỉ số chất lượng: mỗi tháng steward kiểm ngẫu nhiên 3 mô tả so với SQL, mục tiêu 0 mô tả sai.
- Quy tắc mô tả do AI viết: bản nháp AI mở đầu bằng `[AI, chưa duyệt]`. Chỉ steward của bộ dữ liệu đó được gỡ nhãn, sau khi kiểm mô tả với SQL hoặc hệ thống nguồn; commit gỡ nhãn ghi tên steward đã duyệt.
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): steward của mảng dữ liệu đề xuất (trạng thái Nháp). Thuật ngữ chỉ một khối dùng do trưởng khối đó duyệt; thuật ngữ nhiều khối dùng do Chủ tịch Hội đồng Dữ liệu duyệt (trạng thái Đã duyệt). Phiên bản bị thay chuyển sang Ngừng dùng.
- Nhịp rà lại catalog và glossary: hằng tháng steward kiểm ngẫu nhiên 3 mô tả; hằng quý các owner và Chủ tịch Hội đồng Dữ liệu rà toàn bộ catalog và glossary; mỗi khi một bước trong `du-lieu/sql/` hoặc hệ thống nguồn thay đổi, steward cập nhật dòng catalog và lineage trước khi thay đổi có hiệu lực.
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: (1) gỡ nhãn `[AI, chưa duyệt]` mà không duyệt (đã xảy ra ngày 2026-12-02): chặn bằng quy tắc chỉ steward gỡ nhãn và commit ghi tên người duyệt, cộng với kiểm ngẫu nhiên hằng tháng; nhãn bị gỡ mà không ghi người duyệt thì tính là chưa duyệt. (2) bỏ hoặc không thêm các dòng khó để thu nhỏ mẫu số: chặn bằng việc cố định tổng số dòng theo mọi bộ dữ liệu trong lineage (labkit đã bắt mỗi bộ dữ liệu trong sơ đồ lineage phải có một dòng catalog), và buổi rà hằng quý kiểm không thiếu bộ dữ liệu nào.

## Lineage và chất lượng dữ liệu

Điền ở Ngày 4.

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.

## Vòng đời và lưu giữ

Điền ở Ngày 8.
