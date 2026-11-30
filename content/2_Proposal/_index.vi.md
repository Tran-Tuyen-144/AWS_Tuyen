---
title: "Đề xuất giải pháp"
weight: 2
chapter: false
pre: "<b>2.</b> "
description: "Đề xuất Cloud Library Management System trên AWS, gồm kiến trúc, lộ trình, dự toán và kết quả kỳ vọng."
searchTerms: "Cloud Library thư viện số React proposal kiến trúc dự toán"
---

## Cloud Library Management System

### 1. tóm tắt đề xuất

Cloud Library là đề tài nhóm trong chương trình First Cloud AI Journey. Mục tiêu là xây dựng một website dùng chung cho thư viện số và nghiệp vụ sách giấy. Độc giả tra cứu, đọc sách và theo dõi phiếu mượn. Tác giả quản lý bản thảo. Thủ thư và quản trị viên xử lý các công việc theo quyền được cấp.

Phần việc cá nhân tập trung vào frontend React/Vite. Các màn hình chính gồm danh mục, khu vực đọc và nghe sách, thông báo mượn, bản thảo và bộ lọc quản lý. Backend, dữ liệu và vận hành AWS được phân công trong nhóm. Phần Workshop trình bày chi tiết công việc frontend, bản kiểm thử trên máy và việc đối chiếu với mã nguồn tích hợp.

[Xem giải pháp đề xuất](#giai-phap-de-xuat)

{{< section_link ref="/5_Workshop" text="Xem Workshop frontend Cloud Library" >}}

### 2. bài toán và giải pháp đề xuất {#2-bài-toán-và-phạm-vi}

Khi thông tin sách giấy, tệp sách số và phiếu mượn nằm ở các nơi khác nhau, độc giả phải tra cứu nhiều lần để biết có thể đọc hoặc mượn một đầu sách hay không. Nhân sự thư viện cũng khó đối chiếu yêu cầu với số bản đang sẵn sàng.

#### giải pháp đề xuất {#giai-phap-de-xuat}

Nhóm đề xuất một danh mục Cloud Library dùng chung cho sách giấy và sách số. Từ trang chi tiết của một đầu sách, độc giả có thể mở nội dung số được cấp quyền hoặc gửi yêu cầu mượn sách giấy. Trạng thái phiếu và thông báo được cập nhật trong tài khoản để độc giả biết yêu cầu đang chờ, đã duyệt hay đã trả sách.

Tác giả gửi bản thảo qua khu vực riêng. Quản trị viên xét duyệt trước khi nội dung xuất hiện trong danh mục. Thủ thư xử lý yêu cầu, bàn giao và nhận trả trên cùng hệ thống để đối chiếu phiếu với số bản còn sẵn.

Giao diện React/Vite gọi API để lấy dữ liệu theo vai trò. Amazon Cognito xác minh danh tính, backend kiểm tra quyền và trạng thái nghiệp vụ, DynamoDB lưu bản ghi, còn S3 lưu tệp sách. Mục kiến trúc bên dưới mô tả chi tiết cách các dịch vụ kết nối.

#### phạm vi theo vai trò

| Vai trò | Nghiệp vụ trong phạm vi |
| --- | --- |
| Độc giả | Tìm và lọc sách, đọc theo chương hoặc PDF, lưu yêu thích, xem lịch sử và gửi yêu cầu mượn. |
| Tác giả | Soạn bản thảo, đính kèm nội dung số và gửi tác phẩm để xét duyệt. |
| Thủ thư | Xử lý yêu cầu mượn, bàn giao, nhận trả và theo dõi tình trạng bản sách. |
| Quản trị viên | Quản lý tài khoản, danh mục và quyền, xét duyệt tác giả và tác phẩm. |

Kết quả cần kiểm tra được là độc giả mở đúng sách hoặc phiếu, tác giả theo dõi được trạng thái bản thảo và nhân sự xử lý đúng bản ghi theo vai trò.

### 3. kiến trúc giải pháp

{{< media src="images/cloud_library_proposal/system_architecture.png?featherlight=false" alt="Sơ đồ Cloud Library trên AWS Singapore với CloudFront, Cognito, API Gateway, Lambda, S3, DynamoDB, CloudWatch, SES và Gemini." caption="Sơ đồ kiến trúc Cloud Library do nhóm cung cấp. Các tài nguyên vùng đặt tại Singapore (ap-southeast-1)." class="proposal-evidence" >}}

{{< asset_link src="images/cloud_library_proposal/system_architecture.png" text="Mở sơ đồ kiến trúc kích thước gốc" >}}

| Thành phần | Vai trò |
| --- | --- |
| React/Vite, CloudFront và Amazon S3 | React chạy trên trình duyệt. CloudFront phân phối bản build HTTPS và đọc bucket frontend riêng tư qua OAC. |
| Amazon Cognito | Quản lý đăng nhập và xác minh danh tính. API sử dụng JWT để xác thực yêu cầu. |
| Amazon API Gateway và AWS Lambda | Chuyển yêu cầu HTTP vào dịch vụ Node.js/Express và xử lý nghiệp vụ theo quyền. |
| Amazon DynamoDB | Lưu sách, bản thảo, tài khoản, phiếu mượn và các trạng thái cần truy vấn. |
| Amazon S3 nội dung | Lưu bìa, PDF và tệp nội dung. Backend cấp URL ký khi người dùng có quyền truy cập. |
| CloudFormation, IAM và CloudWatch | Quản lý tài nguyên theo stack, cấp quyền triển khai và thu log để đối chiếu sự cố. |
| Secrets Manager và Google Gemini API | Backend lấy khóa từ Secrets Manager khi dùng Gemini. Khóa được quản lý phía máy chủ. |
| EventBridge Scheduler và Amazon SES | Luồng nhắc hạn sử dụng lịch và Lambda gửi email khi môi trường đã bật và cấp đủ quyền. |

Tách bản build khỏi tệp nội dung giúp áp dụng chính sách truy cập theo từng loại dữ liệu. Metadata và trạng thái nghiệp vụ đi qua API. Tệp số được truy cập theo quyền, còn vai trò và chuyển trạng thái được kiểm tra ở backend.

### 4. cách triển khai

1. Chốt luồng nghiệp vụ và dữ liệu nghiệm thu cho bốn vai trò. Xác định sớm trường nào hiển thị trên frontend và điều kiện nào phải kiểm tra ở API.
2. Dựng các màn hình React/Vite bằng dữ liệu mẫu. Kiểm tra danh mục, điều hướng, trạng thái rỗng, lỗi và phản hồi sau khi lưu.
3. Nối các màn hình với API dùng chung. Kiểm tra phiên đăng nhập, tải tệp, danh mục sách và chuyển trạng thái nghiệp vụ trên môi trường thử.
4. Đóng gói và phát hành bản dựng. Nhóm dùng cấu hình CloudFormation để quản lý môi trường, theo dõi log và rà quyền của backend.
5. Kiểm tra theo kịch bản, lưu ảnh và video môn thực tập, ghi riêng các mục còn cần nghiệm thu.

### 5. lộ trình và đầu ra

| Giai đoạn | Đầu ra dự kiến |
| --- | --- |
| Khảo sát và thiết kế | Phạm vi theo vai trò, mô hình dữ liệu, sơ đồ triển khai. |
| Phát triển giao diện | Các màn hình đọc, mượn, tác giả và quản lý có thể thử bằng dữ liệu mẫu. |
| Tích hợp nhóm | Các màn hình chính đọc dữ liệu qua API, có xác thực, lưu tệp và xử lý lỗi. |
| Kiểm thử và bàn giao | Bản build, bộ kịch bản thử, video, tài liệu vận hành và dự toán. |

### 6. dự toán chi phí

Ảnh dự toán sử dụng giả định cho quy mô demo. Phần lớn dịch vụ trong bảng đặt tại Singapore. CloudFront được tính theo cấu hình phân phối và lưu lượng trong ảnh.

| Dịch vụ | Giả định trong bảng dự toán | USD/tháng |
| --- | --- | ---: |
| Amazon CloudFront | 100.000 yêu cầu HTTPS, truyền ra 10 GB | 1,32 |
| AWS Lambda | 100.000 lượt gọi, 30.000 GB-giây trên ARM | 0,42 |
| Amazon S3 | 10 GB-tháng lưu trữ, 1.000 yêu cầu Tier 1 và 10.000 yêu cầu Tier 2 | 0,26 |
| Amazon API Gateway | 100.000 yêu cầu HTTP API | 0,13 |
| Amazon SES | 1.000 lượt gửi tới người nhận | 0,10 |
| Amazon DynamoDB | 1 GB-tháng, 55.000 đơn vị đọc và 11.000 đơn vị ghi | 0,02 |
| **Tổng sáu dịch vụ đã cấu hình** | | **2,25** |

{{< media src="images/cloud_library_proposal/aws_pricing_estimate.png?featherlight=false" alt="Bảng dự toán Cloud Library theo dịch vụ. CloudFront 1,32 USD, Lambda 0,42 USD và Cognito còn ở trạng thái Configure." caption="Ảnh dự toán do nhóm cung cấp, cột Account đã được che." class="proposal-evidence" >}}

{{< asset_link src="images/cloud_library_proposal/aws_pricing_estimate.png" text="Mở ảnh dự toán kích thước gốc" >}}

Cognito còn hiện **Configure**. Mức 2,25 USD/tháng chỉ cộng sáu dòng đã cấu hình, chưa tính Cognito, CloudWatch, Secrets Manager hoặc Gemini. Theo dõi dữ liệu truyền ra CloudFront, vòng đời tệp S3 và lưu lượng API để cập nhật dự toán khi thay đổi quy mô.

### 7. rủi ro và hướng xử lý

| Rủi ro | Cách xử lý dự kiến |
| --- | --- |
| Quyền thao tác sai | Kiểm tra role ở API, rà quyền IAM theo môi trường và giữ bucket ở chế độ riêng tư. |
| Trạng thái giao diện lệch với dữ liệu | Hiển thị phản hồi lưu, đồng bộ lại bản ghi và kiểm thử lỗi mạng, hết phiên hoặc thao tác lặp. |
| Tệp hỏng hoặc đường dẫn hết hạn | Kiểm tra định dạng và kích thước, đối chiếu khóa lưu trữ và cấp URL ký theo thời hạn. |
| Dịch vụ tùy chọn chưa sẵn sàng | Ghi riêng trạng thái Gemini và nhắc hạn. Xác nhận cấu hình và quyền trên môi trường thực tế. |
| Tăng chi phí | Rà giả định tải, theo dõi lưu lượng, đặt cảnh báo ngân sách và dọn đúng tài nguyên thử. |

### 8. kết quả kỳ vọng

Buổi demo đi từ tra cứu danh mục đến đọc nội dung, kiểm tra thông báo mượn và minh họa thao tác lưu bản thảo bằng dữ liệu thử. Người xem có thể đối chiếu màn hình với mã nguồn và, khi được cấp quyền, đối chiếu phản hồi API hoặc log. Hồ sơ bàn giao gồm mã nguồn nhóm, mẫu hạ tầng, bản build, minh chứng và hướng dẫn chạy.

- [Mã nguồn nhóm, nhánh final](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/tree/final)
- [Proposal của Munbetis, tham khảo cấu trúc](https://munbetis.github.io/fcaj-internship-report/vi/2-proposal/)
