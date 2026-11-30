---
title: "Thực hành các luồng giao diện"
weight: 4
chapter: false
pre: "<b>5.4.</b> "
description: "Đối chiếu các màn hình đã làm với component và thao tác kiểm tra."
searchTerms: "Cloud Library React Vite frontend"
---

## khám phá, đọc và nghe sách

Từ trang chủ, mở **Danh mục** và dùng bộ lọc để thu hẹp danh sách. Chọn một thẻ sách để kiểm tra tên, bìa, trạng thái và đường dẫn vào trang đọc. Với sách có nội dung chữ, đổi chương rồi mở bộ nghe để thử phát, tạm dừng và thay đổi tốc độ. Giao diện dùng giọng đọc mà trình duyệt hỗ trợ. Luồng phát tệp âm thanh qua API tùy thuộc cấu hình của nhóm.

- [BookCarousel](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/components/books/BookCarousel.jsx) · [ReaderPage](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/pages/ReaderPage.jsx) · [ReaderAudioPlayer](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/pages/ReaderAudioPlayer.jsx)

## thông báo mượn và lịch sử đọc

Dùng tài khoản thử có phiếu mượn và đã có thông báo. Mở chuông, chọn thông báo liên quan và đối chiếu nội dung phiếu với mã hoặc trạng thái hiển thị. Sau đó kiểm tra chỉ dấu đã đọc và mở lịch sử đọc. Với tài khoản chưa có dữ liệu, kiểm tra trạng thái rỗng. Thông báo ở đây xuất hiện trong ứng dụng.

{{< media src="images/worklog/tuan_5_thong_bao_muon_sach.png?featherlight=false" alt="Minh chứng giao diện mở phiếu từ thông báo" caption="Minh chứng frontend đối chiếu với nhật ký tuần 5." >}}

- [NotificationCenter](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/components/layout/NotificationCenter.jsx)

## bản thảo và quản lý

Trên môi trường thử nghiệm, dùng vai trò tác giả để mở bản nháp, sửa tiêu đề rồi lưu. Kiểm tra trạng thái sau phản hồi và mở lại đúng bản nháp. Với vai trò nhân sự, lọc danh sách theo một từ khóa rồi thay đổi trạng thái lọc. Kiểm tra cả trường hợp có kết quả và không có bản ghi phù hợp.

{{< media src="images/worklog/tuan_6_bo_loc_quan_ly.png?featherlight=false" alt="Minh chứng bộ lọc quản lý" caption="Bộ lọc quản lý trong nhật ký tuần 6." >}}

- [AuthorDraftForm](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/pages/AuthorDraftForm.jsx) · [ManagementPage](https://github.com/Tran-Tuyen-144/CloudLibraryManagementSystem/blob/d9d2cd2437ce05b4bd1be67becebfaee2cdcbfc1/app/src/pages/ManagementPage.jsx)
