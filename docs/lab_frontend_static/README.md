# Lab cơ bản: Kiểm tra gói website tĩnh trên máy cục bộ

Bài này dùng một trang thư viện nhỏ viết bằng HTML và CSS. Mục tiêu là kiểm tra gói ZIP sau khi giải nén có thể phục vụ trang chủ và tệp CSS. Python 3 là đủ để chạy.

## Chạy bài mẫu

Mở PowerShell tại thư mục này và chạy:

```powershell
py -3 .\verify_lab.py
```

Trên macOS hoặc Linux, dùng `python3 verify_lab.py`. Chương trình tự tạo gói ZIP trong thư mục tạm, in SHA-256, giải nén và đối chiếu tệp gốc. Sau đó chương trình mở máy chủ HTTP trên địa chỉ loopback, chạy ba kiểm tra rồi tự dừng.

| Kiểm tra | Kết quả mong đợi |
| --- | --- |
| Mở `/` | HTTP 200 và nội dung trùng với `index.html` |
| Mở `/assets/style.css` | HTTP 200, kiểu `text/css` và nội dung đúng |
| Mở `/missing.css` | HTTP 404 |

`ket_qua.txt` là kết quả chạy mẫu do trợ lý thực hiện ngày 27/11/2026.

## Liên hệ với AWS

Ngày 29/11/2026, bài mẫu được triển khai ở Sydney (`ap-southeast-2`). Các tệp nằm trong một bucket S3 riêng tư. CloudFront dùng OAC để ký yêu cầu đọc từ bucket và dùng `index.html` làm default root object. Trang chủ và CSS trả HTTP 200 qua CloudFront, còn yêu cầu ẩn danh trực tiếp đến object S3 trả HTTP 403. Ảnh minh chứng và các lệnh CloudShell nằm ở mục 5.4–5.5 của workshop.

- [AWS Docs – Restrict access to an Amazon S3 origin](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html)
- [AWS Docs – Specify a default root object](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DefaultRootObject.html)

## Kiểm tra tệp cấu hình CloudFormation

`hosting_template.json` khai báo bucket S3, CloudFront distribution, OAC và bucket policy. Kiểm tra các trường cấu hình trên máy bằng lệnh:

```powershell
py -3 .\check_hosting.py
```

`ket_qua_cau_hinh.txt` lưu kết quả. Chương trình đọc và kiểm tra các trường JSON trên máy cục bộ. Việc tạo tài nguyên và gửi yêu cầu qua CloudFront cần môi trường AWS.
