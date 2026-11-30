---
title: "Tuần 8 · Chuẩn bị kiểm tra gói trên máy"
weight: 8
chapter: false
pre: "<b>1.8.</b> "
description: "09–13/11/2026"
searchTerms: "kiểm tra cục bộ css http 200 404 giải nén"
linkTitle: "Tuần 8"
---

09–13/11/2026

## công việc và kết quả

| Hoạt động hoặc mốc | Nội dung em làm hoặc tìm hiểu | Kết quả |
| --- | --- | --- |
| Gói tệp | Em liệt kê những tệp cần có sau khi giải nén. | Thư mục gốc có `index.html` và thư mục `assets/` có `style.css`. |
| HTTP | Em chọn ba đường dẫn `/`, `/assets/style.css` và `/missing.css`. | Kết quả dự kiến lần lượt là 200, 200 và 404. |
| Chạy lại | Em gộp bước dò tệp và kiểm tra HTTP thành một quy trình. | Có thể dùng lại quy trình đó cho gói bài lab. |

## điều em rút ra

Kiểm tra riêng CSS giúp phát hiện đường dẫn sai dù trang chủ vẫn mở.

## minh chứng

{{< media src="images/worklog/tuan_8_ba_phep_thu_http.png" alt="Ba trường hợp HTTP cần kiểm tra" caption="Ba trường hợp HTTP cần kiểm tra" class="" >}}
