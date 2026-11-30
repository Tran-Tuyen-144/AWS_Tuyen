---
title: "Kiến trúc và luồng dữ liệu"
weight: 3
chapter: false
pre: "<b>5.3.</b> "
description: "Giao diện React, các ranh giới tích hợp và dịch vụ AWS của nhóm."
searchTerms: "Cloud Library React Vite frontend"
---

## kiến trúc nhóm

{{< media src="images/cloud_library_workshop/frontend_flow.svg?featherlight=false" alt="Trình duyệt dùng React, xác thực Cognito và gọi CloudFront. CloudFront phục vụ giao diện từ S3 và chuyển API đến API Gateway và Lambda. Lambda dùng DynamoDB và S3 nội dung." caption="Luồng ở mức tổng quan, đối chiếu với mã nguồn nhánh final." >}}

| Luồng từ frontend | Vai trò của thành phần |
| --- | --- |
| Tải giao diện | CloudFront phân phối các tệp React/Vite từ bucket S3 riêng tư. OAC cho phép CloudFront lấy tệp từ origin. |
| Đăng nhập và gọi API | Amazon Cognito quản lý danh tính. Frontend gửi thông tin phiên qua API và hiển thị phản hồi đăng nhập, hết phiên hoặc thiếu quyền. |
| Danh mục, bản thảo, phiếu mượn | API Gateway và Lambda tiếp nhận yêu cầu. Backend kiểm tra quyền, còn DynamoDB lưu dữ liệu nghiệp vụ. |
| Ảnh bìa và tài liệu | Amazon S3 giữ tệp. Khi luồng yêu cầu tải tệp, backend kiểm tra quyền và cấp URL ký phù hợp. |
| Theo dõi lỗi | Nhóm dùng CloudWatch để xem lỗi backend. Frontend hiển thị phản hồi có thể thao tác được cho người dùng. |

Ở chế độ giao diện mẫu, dữ liệu thử giúp rà bố cục và thao tác. Trong bản gộp, frontend nhận dữ liệu qua adapter API. Các thao tác của độc giả, tác giả và nhân sự vẫn cần backend kiểm tra quyền theo vai trò.

- [Mã gọi API và xử lý phiên](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/api/runtime.js) · [Mẫu hạ tầng của nhóm](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/infra/template.mjs)
