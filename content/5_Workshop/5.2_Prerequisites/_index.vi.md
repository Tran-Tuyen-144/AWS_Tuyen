---
title: "Chuẩn bị và chạy dự án"
weight: 2
chapter: false
pre: "<b>5.2.</b> "
description: "Chạy nhánh final bằng Node.js và PowerShell."
searchTerms: "Cloud Library React Vite frontend"
---

## yêu cầu

Cần Git, Node.js từ **22.12**, npm và kết nối Internet. Các lệnh thực hiện trong PowerShell. Nếu đã có repo, chuyển sang nhánh `final` và vào thư mục `app`.

```powershell
git clone --branch final --single-branch https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem.git
cd CloudLibraryManagementSystem/app
npm ci
npm start
```

Mở địa chỉ terminal in ra, mặc định `http://127.0.0.1:5173/`. Launcher phục vụ giao diện đã build và chuyển tiếp API tới máy chủ AWS dùng chung theo `share.config.json`. Chế độ này cần backend của nhóm đang hoạt động.

## kiểm tra giao diện

1. Mở danh mục, lọc theo tên hoặc thể loại và mở chi tiết sách.
2. Đăng nhập bằng tài khoản kiểm thử được cấp khi kiểm tra yêu thích, tiến độ đọc hoặc thông báo.
3. Dùng môi trường thử nghiệm và dữ liệu đã thống nhất khi kiểm tra lưu bản thảo hay tạo phiếu mượn. Các thao tác lưu trên bản chạy chung có thể ghi vào dữ liệu của nhóm.

- [Hướng dẫn chạy từ mã nguồn final](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/README.md)
