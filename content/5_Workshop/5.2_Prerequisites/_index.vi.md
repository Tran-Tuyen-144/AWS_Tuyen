---
title: "Chuẩn bị"
weight: 2
chapter: false
pre: "<b>5.2.</b> "
description: "Python để kiểm tra trên máy và AWS CLI để triển khai."
searchTerms: "điều kiện chuẩn bị powershell python aws cli"
---

## thực hành cục bộ

Chuẩn bị Python 3, trình duyệt và PowerShell. Từ thư mục mã nguồn đã giải nén, vào thư mục lab và chạy hai lệnh.

```powershell
Set-Location .\static\lab_frontend_static
py -3 verify_lab.py
py -3 check_hosting.py
```

Lệnh đầu đóng gói và giải nén ZIP tạm, sau đó mở máy chủ loopback để thử ba yêu cầu HTTP. Lệnh thứ hai đọc JSON và rà các thuộc tính dùng trong bài. Nếu máy dùng lệnh `python` thì thay `py -3` bằng `python`.

- {{< asset_link src="lab_frontend_static/verify_lab.py" text="Script kiểm tra gói và HTTP" download="yes" >}}
- {{< asset_link src="lab_frontend_static/check_hosting.py" text="Script rà cấu hình" download="yes" >}}
- {{< asset_link src="lab_frontend_static/hosting_template.json" text="Mẫu CloudFormation" download="yes" >}}

## khi triển khai AWS

Mở AWS CloudShell trong tài khoản được cấp quyền quản lý CloudFormation, S3 và CloudFront. Lần thực hành này dùng Sydney (`ap-southeast-2`) cho stack CloudFormation và bucket S3. CloudFront là dịch vụ toàn cầu. Khi chạy lại, xác nhận Region được phép sử dụng trong tài khoản lab.
