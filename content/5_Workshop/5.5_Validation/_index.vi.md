---
title: "Kiểm thử"
weight: 5
chapter: false
pre: "<b>5.5.</b> "
description: "Kết quả HTTP thực tế trên AWS ở Sydney và ảnh minh chứng."
searchTerms: "kiểm thử kết quả http 200 403 404 kiểm tra"
---

## kết quả kiểm thử trên AWS ngày 29/11/2026

Em tải `index.html` và `assets/style.css` lên bucket của stack tại **Sydney (`ap-southeast-2`)**. Sau đó em mở trang **Thư viện mẫu** qua HTTPS và kiểm tra ba yêu cầu trong CloudShell.

| phép thử | kết quả thực tế | nhận xét |
| --- | --- | --- |
| Mở trang chủ qua CloudFront | **HTTP 200** | Trình duyệt hiển thị đúng trang Thư viện mẫu. |
| Mở `/assets/style.css` qua CloudFront | **HTTP 200** | Tệp CSS tải riêng thành công. |
| Truy cập ẩn danh trực tiếp `index.html` qua S3 | **HTTP 403** | S3 từ chối yêu cầu đọc trực tiếp tệp đã tải lên. |

{{< media src="images/lab_evidence/website_cloudfront.png" alt="Trang Thư viện mẫu với tên miền CloudFront trên thanh địa chỉ" caption="Trang mẫu được mở trên trình duyệt qua CloudFront." >}}

{{< media src="images/lab_evidence/kiem_thu_http_sydney.png" alt="CloudShell hiển thị kết quả trang chủ 200, CSS 200 và S3 trực tiếp 403" caption="Kết quả ba yêu cầu HTTP trong CloudShell ngày 29/11/2026." >}}

[Địa chỉ CloudFront ghi nhận lúc kiểm thử](https://d2vtteg8cfsxyu.cloudfront.net). Địa chỉ có thể ngừng hoạt động sau khi tài nguyên được dọn.

## lệnh kiểm thử lại

Trong CloudShell, dùng lại biến từ bước triển khai. Yêu cầu cuối kiểm tra truy cập ẩn danh tới tệp đã tải lên.


```bash
curl -sS -o /dev/null -w 'Homepage: %{http_code}\n' "$website/"
curl -sS -o /dev/null -w 'CSS: %{http_code}\n' "$website/assets/style.css"
curl -sS -o /dev/null -w 'Direct S3: %{http_code}\n' \
  "https://$bucket.s3.$region.amazonaws.com/index.html"
```


## kết quả trên máy trước khi triển khai

Trang chủ và CSS trả HTTP 200. Đường dẫn `/missing.css` trả HTTP 404 trên máy cục bộ.

{{< asset_link src="lab_frontend_static/ket_qua.txt" text="Xem kết quả chạy lab cục bộ" >}} · {{< asset_link src="lab_frontend_static/ket_qua_cau_hinh.txt" text="Xem kết quả rà cấu hình" >}}
