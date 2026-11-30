---
title: "Kết thúc bài thực hành"
weight: 6
chapter: false
pre: "<b>5.6.</b> "
description: "Dừng môi trường phát triển và quản lý dữ liệu thử đúng phạm vi."
searchTerms: "Cloud Library React Vite frontend"
---

## trên máy phát triển

1. Dừng chương trình bằng `Ctrl+C` trong terminal chạy `npm start` hoặc Vite.
2. Giữ lại bản build và checksum có liên quan đến bàn giao nếu cần đối chiếu. Có thể xóa thư mục `dist/` cục bộ sau khi đã lưu bản cần nộp. Lệnh `npm run build` sẽ tạo lại thư mục này.
3. Khi chụp minh chứng, chỉ trình bày dữ liệu thử cần thiết. Đăng xuất khỏi tài khoản dùng để thực hành.

## trên môi trường nhóm

Chạy giao diện theo hướng dẫn chỉ sử dụng hạ tầng có sẵn. Nếu tạo dữ liệu thử được phép, dọn đúng bản ghi thử theo quyền và quy trình của nhóm. Việc thay đổi hoặc dọn bucket, bảng, User Pool và distribution dùng chung thuộc phạm vi vận hành của nhóm.


## kiểm soát chi phí khi kiểm thử

Bản chạy giao diện tại máy có thể gửi yêu cầu tới backend AWS dùng chung. Ưu tiên các thao tác đọc và bộ dữ liệu thử nhỏ khi cần kiểm tra giao diện. Khi nhóm cần dự toán riêng cho môi trường thử, ghi rõ số lượt gọi API, thời gian chạy Lambda, lượng dữ liệu S3 và lưu lượng CloudFront. Đối chiếu chi phí dự toán với dữ liệu theo dõi của môi trường tương ứng.

- [Mã nguồn và hướng dẫn vận hành của nhóm](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/README.md)
