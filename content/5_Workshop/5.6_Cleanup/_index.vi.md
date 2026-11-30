---
title: "Dọn tài nguyên"
weight: 6
chapter: false
pre: "<b>5.6.</b> "
description: "Xóa object mẫu và stack của bài lab."
searchTerms: "dọn dẹp xóa tài nguyên stack"
---

## sau khi kiểm thử AWS

Dùng lại các giá trị lấy từ stack của bài. Kiểm tra bucket chỉ chứa tệp thực hành và tên stack đúng với bài lab. Xóa hai object mẫu trước khi xóa stack để CloudFormation có thể dọn bucket, distribution và OAC.


```bash
aws s3 rm "s3://$bucket/index.html" --region "$region"
aws s3 rm "s3://$bucket/assets/style.css" --region "$region"
aws cloudformation delete-stack --stack-name "$stack" --region "$region"
aws cloudformation wait stack-delete-complete --stack-name "$stack" --region "$region"
```


Nếu xóa stack thất bại, mở mục sự kiện của CloudFormation để xem nguyên nhân. Bucket còn tệp hoặc CloudFront đang trong quá trình vô hiệu hóa có thể ảnh hưởng quá trình xóa. Với lần chạy cục bộ, script tự dọn thư mục tạm sau khi kết thúc.
