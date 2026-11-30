---
title: "Triển khai bài mẫu"
weight: 4
chapter: false
pre: "<b>5.4.</b> "
description: "Đóng gói trên Windows và tạo stack bằng CloudShell ở Sydney."
searchTerms: "bước triển khai cloudformation tài nguyên s3 tải tệp"
---

## chuẩn bị gói tải lên CloudShell

Mở PowerShell trong `static/lab_frontend_static/` rồi nén mẫu CloudFormation và thư mục website. Trong CloudShell, chọn **Actions → Upload file** và tải `fcaj_lab.zip` lên.


```powershell
Compress-Archive -Path .\hosting_template.json, .\site -DestinationPath .\fcaj_lab.zip -Force
```


{{< asset_link src="lab_frontend_static/hosting_template.json" text="Tải hosting_template.json" download="yes" >}}

## tạo stack ở Sydney

Chạy các lệnh dưới đây trong CloudShell. Giữ cùng phiên làm việc để dùng lại tên stack, Region và các giá trị trả về. Chờ stack ở trạng thái `CREATE_COMPLETE` trước khi tải tệp.


```bash
lab_dir=$(mktemp -d "$HOME/fcaj-lab.XXXXXX")
unzip "$HOME/fcaj_lab.zip" -d "$lab_dir"
cd "$lab_dir"

region=ap-southeast-2
stack="fcaj-static-lab-$(date +%Y%m%d-%H%M%S)"
aws cloudformation deploy --template-file hosting_template.json \
  --stack-name "$stack" --region "$region"
```


## tải trang mẫu lên S3


```bash
bucket=$(aws cloudformation describe-stacks \
  --stack-name "$stack" --region "$region" \
  --query "Stacks[0].Outputs[?OutputKey=='BucketName'].OutputValue | [0]" \
  --output text)

website=$(aws cloudformation describe-stacks \
  --stack-name "$stack" --region "$region" \
  --query "Stacks[0].Outputs[?OutputKey=='WebsiteUrl'].OutputValue | [0]" \
  --output text)

aws s3 sync ./site/ "s3://$bucket/" --region "$region"
echo "$website"
```


Lệnh đồng bộ tải `index.html` và `assets/style.css` lên bucket. Mở URL CloudFront được in ra để xem trang.

## xử lý sự cố trong lần triển khai thực tế

- Lần đầu, lệnh dùng Singapore (`ap-southeast-1`) và gặp `AccessDenied` ở `cloudformation:DescribeStacks` do Service Control Policy. Em kiểm tra lệnh đọc stack tại Sydney (`ap-southeast-2`), nhận được thông báo stack chưa tồn tại, rồi tạo stack thành công ở Region đó.
- Trong lúc chờ, em đã bấm Ctrl+C ở CloudShell. Em kiểm tra lại trạng thái stack hiện có ở Sydney trước khi tải tệp lên. Stack trả về thông tin bucket và URL CloudFront, sau đó ba phép thử HTTP đều cho kết quả mong đợi.

{{< section_link ref="/5_Workshop/5.5_Validation" text="Xem ảnh và kết quả kiểm thử AWS" >}}
