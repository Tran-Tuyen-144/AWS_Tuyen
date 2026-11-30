---
title: "Tổng quan và phạm vi frontend"
weight: 1
chapter: false
pre: "<b>5.1.</b> "
description: "Mục tiêu dự án và phần việc cá nhân trong đồ án nhóm."
searchTerms: "Cloud Library React Vite frontend"
---

## bài toán

Độc giả cần tìm sách, phân biệt nội dung có thể đọc trực tuyến với sách có thể mượn, và theo dõi trạng thái từ cùng một giao diện. Tác giả cần biết bản thảo đã lưu hay đang chờ duyệt. Thủ thư cần lọc bản ghi theo trạng thái để chọn đúng việc cần xử lý.

## công việc frontend

| Phần giao diện | Công việc thực hiện |
| --- | --- |
| Khám phá sách | Tổ chức điều hướng, hiển thị thẻ sách và kệ sách, bổ sung vùng khám phá và rà luồng mở chi tiết. |
| Đọc và nghe | Hiển thị nội dung theo chương hoặc PDF, tổ chức điều khiển nghe, tốc độ, âm lượng và giọng đọc theo khả năng trình duyệt. |
| Mượn sách | Rà luồng từ thông báo đến chi tiết phiếu, trạng thái đã đọc và lịch sử của người đọc. |
| Tác giả và quản lý | Rà thao tác tạo và sửa bản thảo, phản hồi sau lưu, lọc theo từ khóa hoặc trạng thái. |
| Bàn giao | Kiểm tra import, lint, build và gói `dist/` để nhóm có bản giao diện kiểm tra lại. |

Giao diện trình bày dữ liệu và trạng thái mà API trả về. Quyền nghiệp vụ, tồn kho, xác thực và lưu trữ dùng chung do các thành phần backend và hạ tầng của nhóm đảm nhiệm.

{{< media src="images/worklog/tuan_4_danh_muc_cloud_library.png?featherlight=false" alt="Giao diện danh mục Cloud Library" caption="Giao diện danh mục ghi nhận trong nhật ký thực tập." >}}
