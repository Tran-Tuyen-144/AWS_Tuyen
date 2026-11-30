---
title: "Tự đánh giá"
weight: 6
chapter: false
pre: "<b>6.</b> "
description: "Minh chứng, kỹ năng và những điểm cần rèn thêm."
searchTerms: "tự đánh giá kỹ năng kết quả"
---

## phần em làm được

Em có thể lần theo một thay đổi từ thành phần React đến trạng thái hoặc yêu cầu API mà nó sử dụng. Em áp dụng cách này khi rà trang khám phá sách, thông báo mượn và biểu mẫu bản thảo. Khi chuẩn bị bàn giao, em kiểm tra bản build, nội dung ZIP và checksum để người nhận có thể nhận diện đúng gói và giải nén lại.

| Kỹ năng | Minh chứng | Điểm cần cải thiện |
| --- | --- | --- |
| Frontend | Rà mã yêu cầu mượn trong thông báo và số phiên bản khi lưu bản thảo | Bổ sung trường hợp phản hồi chậm, thiếu dữ liệu và thất bại |
| Xử lý lỗi | Sửa import khi build rồi kiểm tra gói bàn giao và các URL mẫu | Lưu lệnh, ngày chạy và kết quả ở cùng một chỗ |
| Kiến thức AWS | Giải thích được HTTPS tới CloudFront, yêu cầu tới origin và quyền đọc S3 | Ghi lại các bước xác minh URL CloudFront và URL S3 để có thể kiểm tra lại |
| Làm việc nhóm | Ghi tiến độ frontend và phạm vi kiểm tra bằng dữ liệu mẫu | Thống nhất tình huống API báo lỗi và phản hồi giao diện trước khi chốt việc |
| Tự học và chia sẻ | Chuẩn bị ba bài viết có ví dụ và tham dự ba sự kiện | Gắn mỗi kiến thức mới với một phép thử nhỏ có thể lặp lại |

## việc em cần rèn thêm

Sau lần kiểm thử AWS ngày 29/11, em đã lưu ảnh trình duyệt và kết quả ba yêu cầu HTTP. Em muốn ghi bằng chứng này ngay cùng lệnh đã chạy ở những lần triển khai tiếp theo. Ở phần frontend, em sẽ ghi một trường hợp kiểm thử ngắn cạnh mỗi đầu việc bàn giao.
