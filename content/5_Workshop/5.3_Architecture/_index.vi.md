---
title: "Kiến trúc"
weight: 3
chapter: false
pre: "<b>5.3.</b> "
description: "HTTPS từ trình duyệt, OAC ký yêu cầu và bucket policy."
searchTerms: "sơ đồ kiến trúc drawio oac cloudfront s3 riêng tư"
---

{{< media src="images/architecture_vi.png" alt="Trình duyệt gửi HTTPS đến CloudFront. OAC ký yêu cầu tới bucket Amazon S3 riêng tư." caption="HTTPS cho người xem và yêu cầu được ký ở chặng đến origin" class="" >}}

{{< asset_link src="lab_frontend_static/kien_truc_s3_cloudfront.drawio" text="Tải sơ đồ chỉnh sửa được bằng draw.io" download="yes" >}}

## luồng yêu cầu

1. Người xem mở `/` qua HTTPS. CloudFront dùng `index.html` làm tệp mặc định cho đường dẫn gốc.
2. Khi cần lấy tệp từ origin, CloudFront dùng OAC để ký yêu cầu và gửi đến S3 REST endpoint theo vùng.
3. S3 áp dụng bucket policy. Quyền đọc object được cấp cho dịch vụ CloudFront khi `AWS:SourceArn` xác định đúng distribution của bài lab.
4. Trình duyệt gửi yêu cầu riêng cho `assets/style.css` qua cùng distribution. Bucket bật S3 Block Public Access.

| Cấu hình | Giá trị trong bài |
| --- | --- |
| Origin | S3 REST endpoint theo vùng |
| OAC | S3 · luôn ký · SigV4 |
| Giao thức người xem | Chuyển HTTP sang HTTPS |
| Tệp mặc định | `index.html` |
| Quyền S3 | Bucket owner enforced · bật cả bốn mục chặn truy cập công khai |

[AWS · Restrict access to an Amazon S3 origin](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html) · [AWS · Default root object](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DefaultRootObject.html) · [Bộ biểu tượng kiến trúc AWS](https://aws.amazon.com/architecture/icons/)
