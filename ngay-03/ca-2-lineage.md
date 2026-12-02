# Kiểm tra nhanh · Ca 2 · Citigroup (7/2024)

> Không chấm điểm. Nhóm điền trong 5 phút tổng kết sau Ca 2, đẩy lên fork cùng bài lab.
> Đọc trước `docs/ho-so-ca/citigroup-lineage.md`.

**Nhóm:** MRX
**Vai trong ca này:** dẫn @Thanhnt-da · ghi @dungtran16042003-afk · trình bày @aialphaproduct · phản biện @hann1holic

## 1. Catalog khác lineage ở đâu?

> Mỗi thứ trả lời câu hỏi gì? Một câu cho mỗi thứ.

- Catalog: trả lời có dữ liệu gì, ở đâu, của ai và nghĩa là gì (đơn vị là bộ dữ liệu, bảng, cột, thuật ngữ).
- Lineage: trả lời dữ liệu đi qua những bước nào và bị đổi ở đâu (đơn vị là cạnh nối giữa hai bộ dữ liệu, kèm phép biến đổi).

## 2. Chọn phạm vi

> Nhóm chọn hướng A (từ dưới lên), B (từ trên xuống, bắt đầu từ dữ liệu trọng yếu) hay
> C (kiểm soát bù trước)? Bắt đầu với bao nhiêu phần tử dữ liệu trọng yếu, và là những cái nào?

- Nhóm chọn **hướng B (từ trên xuống)**. Câu hỏi của cơ quan quản lý là "báo cáo nào bị ảnh hưởng", nên cần truy ngược từ báo cáo quan trọng về nguồn. Hướng A mất nhiều năm mới thấy kết quả ở báo cáo. Hướng C (đối soát tay) chính là cách đã bị chê là không hiệu quả.
- Bắt đầu với **4 CDE** nằm trên đường đi của doanh thu tới ngân sách Marketing: `so_tien` và `don_vi` (bảng `thanh_toan`), `gia_cuoc_vnd` (bảng `chuyen_di`), `doanh_thu_vnd` (bảng `doanh_thu_theo_kenh`). Tiêu chí "trọng yếu": sai thì kéo theo quyết định chia ngân sách và số liệu Ban điều hành đọc, như lỗi 18% của kênh đối tác.

## 3. Ai sở hữu lineage?

> Chức danh chịu trách nhiệm khi lineage sai hoặc lỗi thời.

- Trưởng khối Tài chính, vì là owner của bảng `doanh_thu_theo_kenh` trong catalog. Khi lineage sai hoặc lỗi thời thì người này chịu trách nhiệm. Thay đổi chạm nhiều khối thì lên Chủ tịch Hội đồng Dữ liệu duyệt.

## 4. Áp vào CaseCo: lineage doanh thu theo kênh

> Năm bước từ nguồn tới con số trên dashboard. Đánh dấu bước làm thay đổi con số và
> ghi ai cần được báo khi bước đó đổi.

| # | Bước | Đổi con số? | Báo cho ai |
| --- | --- | --- | --- |
| 1 | Nhật ký sự kiện ứng dụng | Không trực tiếp (chỉ ghi sự kiện đặt, nhận, kết thúc, hủy) | Trưởng khối Vận hành, Steward dữ liệu chuyến đi |
| 2 | Bảng dữ liệu chuyến đi | Có: gộp sự kiện thành một dòng mỗi chuyến, lọc `trang_thai` và `ket_thuc_luc` | Trưởng khối Vận hành, Steward dữ liệu chuyến đi, Trưởng khối Tài chính, Trưởng Marketing |
| 3 | Bảng thanh toán | Có: `don_vi` khác VND làm sai tổng tiền | Trưởng khối Tài chính, Steward dữ liệu doanh thu, Trưởng Marketing |
| 4 | Bảng doanh thu theo kênh | Có, và đây là nơi lỗi phát sinh: `SUM(so_tien)` cộng cả khoản `nghin_VND` mà không quy đổi | Trưởng khối Tài chính, Steward dữ liệu doanh thu, Trưởng Marketing, Giám đốc điều hành |
| 5 | Dashboard doanh thu | Có: tính % so tuần trước nên khuếch đại lỗi ở bước 4 | Trưởng khối Tài chính, Steward dữ liệu doanh thu, Trưởng Marketing, Giám đốc điều hành |
