---
title: "Tuần 9 · Vẽ luồng yêu cầu qua CloudFront và S3"
weight: 9
chapter: false
pre: "<b>1.9.</b> "
description: "16–20/11/2026"
searchTerms: "kiến trúc sơ đồ cloudfront s3 origin https"
linkTitle: "Tuần 9"
---

16–20/11/2026

## công việc và kết quả

| Hoạt động hoặc mốc | Nội dung em làm hoặc tìm hiểu | Kết quả |
| --- | --- | --- |
| Trình duyệt | Em vẽ chặng HTTPS từ trình duyệt đến CloudFront. | Em xác định địa chỉ mà người xem mở. |
| Origin | Em thêm OAC ở chặng CloudFront đọc từ S3 REST origin. | Em chỉ ra nơi yêu cầu được ký và nơi kiểm tra quyền đọc tệp. |
| 20/11 | Em chuẩn bị mô tả kiến trúc và ghi `index.html` là tệp mặc định ở đường dẫn gốc. | Sơ đồ đi cùng thứ tự kiểm thử khi triển khai AWS. |

## điều em rút ra

Nhìn sơ đồ có thể thấy yêu cầu đi đến đâu và quyền được kiểm tra tại chặng nào.

## minh chứng

{{< media src="images/worklog/tuan_9_cau_hinh_cloudfront.png" alt="Origin, HTTPS và tệp mặc định" caption="Origin, HTTPS và tệp mặc định" class="" >}}
