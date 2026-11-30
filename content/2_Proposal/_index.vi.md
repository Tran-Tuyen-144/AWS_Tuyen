---
title: "Đề xuất giải pháp"
weight: 2
chapter: false
pre: "<b>2.</b> "
description: "Website tĩnh qua CloudFront với bucket S3 riêng tư."
searchTerms: "đề xuất triển khai hạ tầng"
---

## bài toán

Khi phát hành một website tĩnh, trang chủ và các tệp giao diện đều phải tải đúng. Em chọn kiểm tra gói trên máy trước, sau đó chuẩn bị phương án cho người dùng truy cập bằng HTTPS qua CloudFront, với các tệp nằm trong bucket S3 riêng tư.

## phạm vi và sản phẩm

| Hạng mục | Sản phẩm |
| --- | --- |
| Website mẫu | Một trang HTML, một tệp CSS và đường dẫn tương đối giữa hai tệp |
| Kiểm tra cục bộ | Nén, giải nén và thử trang chủ, CSS và đường dẫn thiếu tệp qua HTTP |
| Hạ tầng AWS dự kiến | S3 REST origin riêng tư, CloudFront và Origin Access Control |
| Bàn giao | Mã mẫu, CloudFormation, sơ đồ có thể chỉnh sửa và các phép thử |

## các mốc thực hiện

1. Xác định trình duyệt cần tải những tệp nào để hiển thị trang mẫu.
2. Chạy thử trên máy và lưu mã HTTP của từng đường dẫn.
3. Đọc sơ đồ và kiểm tra bucket policy chỉ cấp quyền đọc cho distribution đã khai báo.
4. Khi có tài khoản và quyền phù hợp, triển khai bài mẫu, ghi lại phản hồi thực tế và dọn tài nguyên sau khi kiểm thử.

## chi phí và tiêu chí nghiệm thu

Chi phí khi triển khai phụ thuộc lượt yêu cầu, dung lượng lưu trữ và lưu lượng qua CloudFront. Phần chạy cục bộ dùng Python và các tệp tĩnh. Trên AWS, ba tiêu chí là mở được trang chủ qua HTTPS, tải CSS riêng thành công và nhận phản hồi từ chối khi truy cập ẩn danh vào một tệp có sẵn qua URL S3. Ngày 29/11/2026, em thực hiện cả ba phép thử ở Sydney. Kết quả lần lượt là HTTP 200, 200 và 403. {{< section_link ref="/5_Workshop/5.5_Validation" text="Xem minh chứng kiểm thử" >}}.

{{< section_link ref="/5_Workshop" text="Mở hướng dẫn và mã bài mẫu" anchor="" >}}
