---
title: "Kiểm thử và đối chiếu kết quả"
weight: 5
chapter: false
pre: "<b>5.5.</b> "
description: "Kiểm tra đầu ra frontend và phân biệt kết quả đã ghi nhận với ca cần thử lại."
searchTerms: "Cloud Library React Vite frontend"
---

## kết quả đã ghi nhận

| Hạng mục | Kết quả ghi trong nhật ký |
| --- | --- |
| Danh mục và khám phá sách | Rà điều hướng và tệp cung cấp dữ liệu cho kệ sách. |
| Thông báo mượn | Đối chiếu mã phiếu khi mở từ thông báo và trạng thái đọc. |
| Bản thảo và bộ lọc | Rà dữ liệu tạo mới, chỉnh phiên bản đã có và trường lọc theo trạng thái. |
| Bàn giao frontend | Chạy lint và build sau khi xử lý import `BookCopiesPanel`. Nén `dist/`, đối chiếu SHA-256 và giải nén kiểm tra `index.html` cùng thư mục tài nguyên. |

{{< media src="images/worklog/tuan_10_dong_goi_frontend.png?featherlight=false" alt="Minh chứng đóng gói frontend Cloud Library" caption="Đóng gói bản dựng frontend trong giai đoạn bàn giao." >}}

## kiểm tra lại từ mã nguồn

```powershell
npm ci
npm run lint
npm run build
```

Sau khi build, kiểm tra `dist/index.html` và các tệp JavaScript, CSS được tham chiếu. Dùng hướng dẫn chạy ở mục chuẩn bị để thử lại các kịch bản giao diện. Với lỗi tích hợp, kiểm tra phản hồi HTTP trong tab **Network**, đối chiếu với trạng thái hiển thị, rồi chuyển cho nhóm backend kèm thời điểm và thông tin yêu cầu phù hợp. Kết quả của frontend dùng dữ liệu mẫu và kết quả nghiệm thu tích hợp trên AWS được ghi riêng.

- [Quy trình kiểm tra của nhóm trong nhánh final](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/README.md)
