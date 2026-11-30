---
title: "Tuần 7 · Đọc bucket policy dành cho CloudFront"
weight: 7
chapter: false
pre: "<b>1.7.</b> "
description: "02–06/11/2026"
searchTerms: "quyền đọc s3 bucket policy cloudfront oac"
linkTitle: "Tuần 7"
---

02–06/11/2026

## công việc và kết quả

| Hoạt động hoặc mốc | Nội dung em làm hoặc tìm hiểu | Kết quả |
| --- | --- | --- |
| Principal | Em đọc định danh dịch vụ `cloudfront.amazonaws.com` trong bucket policy mẫu. | Em xác định được dịch vụ gửi yêu cầu có xác thực đến origin. |
| Quyền đọc | Em đối chiếu `s3:GetObject` với ARN của các object trong bucket. | Em thấy quyền cấp ở đây là quyền đọc tệp. |
| Điều kiện | Em kiểm tra `AWS:SourceArn` trỏ đến distribution trong template. | Em ghi hai phép thử AWS qua CloudFront và qua URL object S3. |

## điều em rút ra

Em có thể rà chính sách qua template trong lúc chưa chạy được trên AWS.

## minh chứng

{{< media src="images/worklog/tuan_7_s3_bucket_policy.png" alt="Bucket policy giới hạn quyền cho CloudFront" caption="Bucket policy giới hạn quyền cho CloudFront" class="" >}}
