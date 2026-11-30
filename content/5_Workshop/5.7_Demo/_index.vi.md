---
title: "Video demo đồ án Cloud Library"
weight: 7
chapter: false
pre: "<b>5.7.</b> "
description: "Minh chứng frontend, video demo và đối chiếu mã cuối."
searchTerms: "video demo đồ án nhóm audio đọc sách react gemini frontend"
---

{{< section_link ref="/5_Workshop/5.5_Validation" text="Xem ảnh bài lab chạy qua CloudFront và kết quả HTTP ngày 29/11/2026" >}}

## minh chứng đồ án nhóm

Cloud Library Management System là đồ án nhóm về tra cứu, đọc sách, theo dõi phiếu mượn và quản lý thư viện. Video minh họa môi trường frontend em làm trong kỳ thực tập. Công việc của em tập trung vào giao diện React và Vite, gồm phần khám phá sách, thông báo mượn, thao tác bản thảo và trải nghiệm người đọc.

{{< demo_video label="Video demo Cloud Library Management System" download="Tải video demo định dạng MP4" >}}

## đối chiếu bản mã cuối

| Vị trí | Nội dung kiểm tra |
| --- | --- |
| `app/src/` | Giao diện React và các màn hình của độc giả, tác giả và quản trị viên |
| `app/src/pages/ReaderAudioPlayer.jsx` | Chia văn bản đọc theo đoạn và dùng chức năng đọc của trình duyệt |
| `app/src/services/voiceService.js` | Hỗ trợ giọng đọc trình duyệt và luồng API tùy cấu hình để nhận URL âm thanh |
| `app/server/` và `app/infra/` | Backend và hạ tầng AWS của nhóm, gồm API Gateway, Lambda, DynamoDB, S3, Cognito và CloudFront |

Ở giai đoạn frontend, em dùng dữ liệu demo để kiểm tra cục bộ. Kho mã cuối ghi nhận backend AWS dùng chung của nhóm và tích hợp Gemini. Em dùng bản mã này để đối chiếu mô tả đồ án sau mốc chốt nhật ký 27/11.

[Cloud Library bản final · d9d2cd2](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/tree/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1)
