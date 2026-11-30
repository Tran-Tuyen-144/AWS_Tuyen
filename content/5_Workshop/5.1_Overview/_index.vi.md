---
title: "Giới thiệu"
weight: 1
chapter: false
pre: "<b>5.1.</b> "
description: "Bài thực hành cục bộ và triển khai trên AWS."
searchTerms: "giới thiệu mẫu html css"
---

Bài thực hành bắt đầu từ hai tệp cục bộ gồm một trang HTML và tệp CSS. Sau khi nén và giải nén, em kiểm tra bản mở lại qua HTTP. Trên AWS, em đã dùng CloudFront để phân phối hai tệp này, với bucket S3 riêng tư làm origin.

## sản phẩm của bài lab

- Gói có thể giải nén, chứa `index.html` và `assets/style.css`.
- Kết quả cục bộ cho thấy trang chủ và CSS trả 200, đường dẫn thiếu tệp trả 404.
- CloudFormation khai báo S3 origin riêng tư, CloudFront, OAC và chính sách đọc giới hạn.
- Kết quả kiểm thử HTTPS và truy cập trực tiếp S3 kèm ảnh trình duyệt và CloudShell.

{{< asset_link src="lab_frontend_static/site/index.html" text="Mở trang HTML/CSS minh họa" >}}
