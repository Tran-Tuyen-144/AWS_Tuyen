---
title: "Đề xuất giải pháp"
weight: 2
chapter: false
pre: "<b>2.</b> "
description: "Đề xuất bài lab tạo ảnh thu nhỏ trên AWS."
searchTerms: "đề xuất triển khai hạ tầng"
---

## 1. tóm tắt đề xuất

Đề tài **Tạo ảnh thu nhỏ trên AWS** dự kiến xây dựng một quy trình xử lý ảnh theo yêu cầu. Bài lab nhận ảnh JPG hoặc PNG, trả về ảnh JPEG có cạnh dài tối đa 320 px và lưu hai bản vào Amazon S3 riêng tư. Mục tiêu là tìm hiểu cách nối API Gateway, Lambda, S3 và CloudWatch trong một bài thực hành có thể lặp lại.

## 2. bài toán, mục tiêu và phạm vi

Trang hiển thị danh sách ảnh cần bản xem trước nhẹ để giảm dữ liệu tải về. Nếu người quản lý phải tự đổi kích thước từng tệp, thao tác dễ lặp lại và kích thước đầu ra không đồng nhất. Giải pháp dự kiến là gửi mỗi ảnh đến một API để tạo thumbnail tự động.

| Hạng mục | Phạm vi dự kiến |
| --- | --- |
| Đối tượng sử dụng | Sinh viên thực hành AWS và người cần tạo ảnh xem trước cho trang có danh sách ảnh. |
| Dữ liệu đầu vào | JPG hoặc PNG tĩnh tối đa 2 MiB và 16 triệu pixel. Dùng ảnh mẫu cho bài lab. |
| Kết quả | JPEG giữ tỷ lệ gốc, cạnh dài tối đa 320 px, ảnh nhỏ giữ nguyên kích thước. |
| Phạm vi kiểm thử | Gọi API bằng CloudShell, đối chiếu kích thước JPEG, object trên S3 và nhật ký CloudWatch. |

## 3. kiến trúc đề xuất

{{< media src="images/thumbnail_proposal/architecture.png?featherlight=false" alt="Luồng đề xuất qua API Gateway, Lambda, S3 và CloudWatch. Giao diện GitHub Pages là phương án cho giai đoạn sau." caption="Sơ đồ kiến trúc dự kiến. Giai đoạn thực hành dùng CloudShell để gửi ảnh trực tiếp tới API. Giao diện tĩnh có thể được bổ sung ở giai đoạn sau." >}}

{{< asset_link src="images/thumbnail_proposal/architecture.drawio" text="Tải bản tham khảo draw.io" download="yes" >}}

1. Máy khách gửi ảnh qua HTTPS đến `POST /thumbnail` trên API Gateway.
2. Lambda kiểm tra tệp rồi dùng Pillow để chỉnh hướng ảnh, giữ tỷ lệ và tạo JPEG.
3. Lambda lưu dữ liệu vào hai tiền tố `originals/` và `thumbnails/` trong S3, ghi kết quả xử lý vào CloudWatch và trả JPEG về máy khách qua API Gateway.

| Thành phần | Lý do lựa chọn |
| --- | --- |
| Amazon API Gateway HTTP API | Cung cấp một endpoint HTTPS cho bài lab, chuyển yêu cầu đến Lambda và cho phép giới hạn tốc độ. |
| AWS Lambda | Bài lab có tải nhỏ, không đều. Hàm chỉ chạy khi có yêu cầu và có thể dùng Python với Pillow để xử lý ảnh. |
| Amazon S3 | Phù hợp lưu tệp gốc và kết quả. Có thể tách nhóm tệp theo tiền tố, chặn truy cập công khai và đặt Lifecycle. |
| Amazon CloudWatch | Dùng log để đối chiếu từng lần xử lý và dùng metric `Lambda Errors` để theo dõi lỗi thực thi. |
| AWS IAM và AWS CloudFormation | IAM giới hạn quyền ghi của Lambda. CloudFormation giúp tạo lại hạ tầng với cùng cấu hình và dọn tài nguyên theo stack. |

Thiết kế dự kiến chặn truy cập công khai vào S3, cấp quyền ghi theo tiền tố cho Lambda và giới hạn kích thước ảnh. Dùng CloudFormation để lặp lại môi trường, CloudWatch để theo dõi lỗi và Lifecycle để giảm lượng dữ liệu lưu lâu. Các lựa chọn này gắn với bảo mật, vận hành và tối ưu chi phí trong AWS Well-Architected.

## 4. kế hoạch triển khai kỹ thuật

1. Chuẩn bị ảnh ngang, ảnh dọc và một tệp văn bản để thử lỗi. Dùng `us-east-1` để thống nhất cấu hình lab và dự toán.
2. Đóng gói mã xử lý ảnh trên CloudShell. Dùng AWS Console để tạo stack CloudFormation và lấy endpoint từ tab **Outputs**.
3. Gửi các tệp thử qua API. Mở Amazon S3 để đối chiếu object, rồi mở CloudWatch để xem log, số lần gọi và trạng thái alarm.
4. Ghi kết quả thu được, xuất bản dự toán từ AWS Pricing Calculator và dọn tài nguyên khi kết thúc lab.

{{< section_link ref="/5_Workshop/thumbnail_lab" text="Mở hướng dẫn thực hành và chụp minh chứng" >}}

## 5. lộ trình dự kiến

| Buổi | Công việc | Đầu ra dự kiến |
| --- | --- | --- |
| 1 | Chốt phạm vi, sơ đồ và các ca kiểm thử. | Bản đề xuất và sơ đồ có thể chỉnh sửa. |
| 2 | Chuẩn bị mã và triển khai hạ tầng. | Stack tạo thành công và có endpoint để kiểm thử. |
| 3 | Thử đầu vào hợp lệ và không hợp lệ. | Bảng mã HTTP, kích thước JPEG, kết quả kiểm tra S3 và CloudWatch. |
| 4 | Hoàn thiện dự toán, ghi lại kết quả và dọn tài nguyên. | Dự toán đã lưu, tài liệu thao tác và trạng thái dọn stack. |

## 6. dự toán chi phí

Kịch bản tham khảo tại **N. Virginia (`us-east-1`)** gồm 1.000 ảnh/tháng, khoảng 500 KB/ảnh gốc và 50 KB/ảnh kết quả. Dự tính tối đa 2.000 lượt HTTP tính phí khi tính cả preflight cho phương án web. Giả định Lambda x86_64 chạy trung bình 300 ms với 512 MB bộ nhớ.

| Dịch vụ | Thông số dự kiến | USD/tháng tham khảo |
| --- | --- | ---: |
| API Gateway HTTP API | 2.000 lượt tính phí và 0,05 GB dữ liệu trả về. | 0,0065 |
| Lambda | 1.000 lần gọi, 512 MB, 300 ms/lần. | 0,0027 |
| S3 Standard | 2.000 lượt ghi và trung bình 0,03 GB lưu trữ. | 0,0107 |
| CloudWatch | 0,01 GB log đưa vào, 0,003 GB lưu trữ và một alarm tiêu chuẩn. | 0,1051 |
| **Tổng trước ưu đãi và thuế** | | **Khoảng 0,125** |

Bảng dùng đơn giá công bố và các giả định ở trên. Link dự toán đã lưu sẽ bổ sung sau khi nhập thông số vào [AWS Pricing Calculator](https://calculator.aws/#/addService). Tham khảo đơn giá tại [API Gateway](https://aws.amazon.com/api-gateway/pricing/), [Lambda](https://aws.amazon.com/lambda/pricing/), [S3](https://aws.amazon.com/s3/pricing/) và [CloudWatch](https://aws.amazon.com/cloudwatch/pricing/).

Ảnh thử dự kiến tự hết hạn sau một ngày, log giữ bảy ngày. Sau khi thu đủ minh chứng, làm rỗng bucket ảnh, xóa stack và xóa bucket gói triển khai của bài lab.

## 7. rủi ro và hướng xử lý

| Rủi ro | Hướng xử lý dự kiến |
| --- | --- |
| Ảnh lỗi hoặc vượt giới hạn | Kiểm tra nội dung, số pixel và dung lượng trước khi xử lý. Trả phản hồi HTTP phù hợp. |
| Quyền IAM chưa đủ khi tạo stack | Kiểm tra quyền của tài khoản thực hành và xem sự kiện lỗi đầu tiên trong CloudFormation. |
| Ảnh bị đọc trực tiếp từ S3 | Bật Block Public Access và giới hạn quyền truy cập theo vai trò. |
| Phát sinh chi phí ngoài kế hoạch | Giới hạn tốc độ API, dùng ảnh mẫu nhỏ, rút ngắn thời gian lưu và dọn tài nguyên sau lab. |

## 8. kết quả kỳ vọng

- Ảnh ngang 1280 × 720 trả về HTTP 200 và JPEG 320 × 180.
- Ảnh dọc 720 × 1280 trả về HTTP 200 và JPEG 180 × 320.
- Tệp văn bản bị từ chối với HTTP 415. Dữ liệu hỏng khai báo là JPEG bị từ chối với HTTP 400.
- Có thể đối chiếu một lượt chạy thành công bằng mã ảnh trong log và hai object tương ứng trên S3.

Đây là bản đề xuất. Kết quả trên AWS và minh chứng web sẽ được ghi ở giai đoạn thực hành.
