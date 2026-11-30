---
title: "Tuần 10 · Bàn giao frontend và chạy mẫu cục bộ"
weight: 10
chapter: false
pre: "<b>1.10.</b> "
description: "23–27/11/2026"
searchTerms: "bàn giao lint build zip checksum giải nén sha256"
linkTitle: "Tuần 10"
---

23–27/11/2026

## công việc và kết quả

| Hoạt động hoặc mốc | Nội dung em làm hoặc tìm hiểu | Kết quả |
| --- | --- | --- |
| 23–24/11 | Em xem ghi chú bàn giao và cập nhật trạng thái frontend. | Ghi chú phân biệt phần build giao diện với phần tích hợp của nhóm. |
| Bản build | Sau khi xử lý import `BookCopiesPanel`, em chạy lint và build, nén `dist/`, đối chiếu SHA-256 và giải nén thử. | Bản mở lại có `index.html` và `assets/`. |
| 26/11 | Em ghi mốc bàn giao mã Cloud Library Complete. | Nhóm có mã và ghi chú liên quan để đối chiếu. |
| 27/11 | Bài website tĩnh được chạy mẫu cục bộ. | Trang chủ và CSS trả HTTP 200, đường dẫn thiếu trả HTTP 404. Phần kiểm tra trên AWS vẫn đang chờ. |

## điều em rút ra

Em ghi riêng kết quả đã kiểm tra trên gói và các bước sẽ kiểm tra khi có môi trường AWS.

## minh chứng

{{< media src="images/worklog/tuan_10_dong_goi_frontend.png" alt="Các bước đóng gói frontend" caption="Các bước đóng gói frontend" class="" >}}

{{< media src="images/worklog/tuan_10_moc_commit_ban_giao.png" alt="Các mốc cập nhật mã nguồn" caption="Các mốc cập nhật mã nguồn" class="" >}}
