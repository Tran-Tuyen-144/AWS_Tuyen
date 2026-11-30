---
title: "Tuần 3 · Đọc tuyến IPv4 trong VPC"
weight: 3
chapter: false
pre: "<b>1.3.</b> "
description: "05–09/10/2026"
searchTerms: "định tuyến vpc ipv4 nat subnet ec2"
linkTitle: "Tuần 3"
---

05–09/10/2026

## công việc và kết quả

| Hoạt động hoặc mốc | Nội dung em làm hoặc tìm hiểu | Kết quả |
| --- | --- | --- |
| Sơ đồ | Em xác định EC2 ở subnet riêng tư, NAT Gateway ở subnet công khai và Internet Gateway. | Em phân biệt vị trí máy và bảng định tuyến trước khi lần theo gói tin. |
| Bảng định tuyến | Em đọc tuyến `0.0.0.0/0` ở subnet riêng tư đến NAT, sau đó đọc tuyến của subnet công khai đến Internet Gateway. | Em ghi lại điểm đến của mỗi chặng trên sơ đồ. |
| Phạm vi | Em đối chiếu ví dụ EC2 với bài website tĩnh. | Em giải thích được vì sao bài cá nhân dùng S3 và CloudFront để phục vụ tệp. |

## điều em rút ra

Phần học này dùng sơ đồ và bảng định tuyến minh họa.

## minh chứng

{{< media src="images/worklog/tuan_3_bang_dinh_tuyen_ipv4.png" alt="Hai tuyến mặc định trong ví dụ IPv4" caption="Hai tuyến mặc định trong ví dụ IPv4" class="" >}}
