---
title: "Tạo ảnh thu nhỏ trên AWS"
description: "Hướng dẫn thực hành và chụp minh chứng trên AWS."
weight: 8
hidden: true
disableNextPrev: true
outputs: ["HTML"]
---

## 1. tổng quan

Bài lab nhận ảnh JPG hoặc PNG qua API Gateway. Lambda tạo JPEG giữ tỷ lệ với cạnh dài tối đa 320 px, lưu ảnh gốc và ảnh kết quả vào S3 riêng tư rồi trả JPEG. CloudWatch ghi log xử lý và theo dõi lỗi Lambda. Bài thực hành gọi API từ CloudShell để kiểm tra luồng này.

{{< section_link ref="/2_Proposal" text="Mở đề xuất, sơ đồ kiến trúc và dự toán" >}}

## 2. chuẩn bị

- Đăng nhập AWS Management Console, chọn **US East (N. Virginia) · us-east-1**, rồi mở **CloudShell**.
- Tài khoản cần quyền tạo tài nguyên CloudFormation, S3, Lambda, API Gateway, IAM và CloudWatch cho bài lab. Khi báo `AccessDenied`, xem quyền của thao tác bị từ chối trước khi chạy lại.
- Tải gói dưới đây gồm template, trình xử lý và ba tệp thử. Giữ riêng bucket và stack do bài lab tạo để dọn ở cuối.

{{< asset_link src="lab_thumbnail/aws_thumbnail_lab.zip" text="Tải aws_thumbnail_lab.zip" download="yes" >}}

## 3. đóng gói trên CloudShell

Trong **CloudShell → Actions → Upload file**, tải `aws_thumbnail_lab.zip` lên. Chạy trong **CloudShell**:

```bash
lab_dir=$(mktemp -d "$HOME/thumbnail-lab.XXXXXX")
unzip "$HOME/aws_thumbnail_lab.zip" -d "$lab_dir"
cd "$lab_dir"
bash prepare_console.sh
```

Script chuẩn bị Pillow, đóng gói Lambda và tải mã cùng template lên một bucket riêng tư. Giữ tab CloudShell và các giá trị **Stack name**, **Template S3 URL**, **ArtifactBucket** và **ArtifactKey** mà script in ra.

## 4. tạo stack trên AWS Console

1. Mở **CloudFormation** ở `us-east-1`. Chọn **Create stack → With new resources (standard)**.
2. Chọn **Choose an existing template → Amazon S3 URL**. Dán **Template S3 URL** đã in, rồi bấm **Next**.
3. Nhập **Stack name**, **ArtifactBucket** và **ArtifactKey** đúng theo CloudShell. Giữ **BrowserOrigin** là `http://localhost:8000` cho bài lab.
4. Ở **Configure stack options**, xác nhận CloudFormation được tạo tài nguyên IAM. Chọn **Next → Submit**.
5. Chờ `CREATE_COMPLETE`. Trong **Resources**, kiểm tra API Gateway, Lambda, bucket ảnh, log group và alarm. Trong **Outputs**, xem **Endpoint**, **ImageBucket**, **LogGroup** và **Alarm**.

Nếu stack lỗi, mở **Events** và xem cột **Status reason** của tài nguyên báo `CREATE_FAILED` đầu tiên.

## 5. kiểm thử và chụp minh chứng

Quay lại CloudShell, trong cùng thư mục đã chuẩn bị, chạy:

```bash
bash verify_console.sh
```

| Tệp thử | Kết quả cần đối chiếu |
| --- | --- |
| `landscape.jpg` | HTTP 200, JPEG 320 × 180 px. |
| `portrait.jpg` | HTTP 200, JPEG 180 × 320 px. |
| `invalid.txt` | HTTP 415 và lỗi `unsupported_type`. |

Script lưu ảnh trả về, nội dung lỗi và header trong thư mục `results/`. Với hai ảnh hợp lệ, script dùng `x-image-id` để kiểm tra cả tệp gốc và tệp kết quả có trên S3. Có thể tải JPEG từ CloudShell qua **Actions → Download file** bằng đường dẫn đầy đủ mà script in ra, ví dụ tệp `landscape.jpg` trong `results/`.

| Ảnh cần chụp | Mở ở đâu | Chi tiết cần thấy |
| --- | --- | --- |
| 01 · Stack | **CloudFormation → Stacks → stack vừa tạo → Resources** | Trạng thái `CREATE_COMPLETE` và các tài nguyên của bài lab. |
| 02 · Kiểm thử | **CloudShell**, sau khi chạy `verify_console.sh` | Các mã 200, 200, 415; hai kích thước JPEG và kết quả kiểm tra object. |
| 03 · Lưu trữ | **S3 → bucket từ ImageBucket → Objects** | Hai tiền tố `originals/` và `thumbnails/`. Mở từng tiền tố để đối chiếu cùng mã ảnh nếu cần. |
| 04 · Nhật ký | **CloudWatch → Logs → Log groups → nhóm từ LogGroup → log stream mới nhất** | Dòng `processed` có `image_id`, kích thước ảnh và dòng `rejected` của tệp văn bản. |
| 05 · Giám sát | **CloudWatch → Alarms → All alarms → alarm từ output Alarm** | Metric `Errors` của Lambda và trạng thái đang hiển thị. Yêu cầu HTTP 415 là lần từ chối đúng thiết kế, nên không làm alarm lỗi thực thi bật. |
| 06 · Ảnh kết quả | Mở JPEG vừa tải từ CloudShell | Chụp ảnh cùng thông tin kích thước hoặc kèm ảnh số 02 để đối chiếu. |

Ảnh và trạng thái sẽ được ghi nhận sau khi thực hành trên tài khoản AWS.

## 6. dọn tài nguyên sau khi chụp xong

1. Trong **S3**, mở đúng bucket **ImageBucket** của stack và chọn **Empty** để xóa các object ảnh. Kiểm tra tên trước khi xác nhận.
2. Trong **CloudFormation**, xóa đúng stack bài lab. Chờ stack xóa xong rồi quay lại S3.
3. Trong **S3**, làm rỗng và xóa bucket **ArtifactBucket** đã tạo riêng ở bước 3. Bucket này chỉ chứa gói Lambda và template của lần chạy. Nếu chưa rõ tên, mở `lab.env` trong thư mục CloudShell để đối chiếu.

## tài liệu tham khảo

- [AWS CloudShell](https://docs.aws.amazon.com/cloudshell/latest/userguide/getting-started.html)
- [Tạo stack từ CloudFormation Console](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-create-stack.html)
- [Xem log Lambda trong CloudWatch](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-view.html)
