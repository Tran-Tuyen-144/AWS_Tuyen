# Workshop cá nhân · Trần Mộng Tuyền

## mở bản xem trước trên Windows

1. Nhấp phải vào tệp ZIP, chọn **Extract All… / Giải nén tất cả…**.
2. Mở thư mục `AWS_Tuyen` vừa giải nén.
3. Nhấp đúp `WORKSHOP.html`. Tệp mở bản tiếng Việt trong trình duyệt. Chọn **English** ở đầu trang hoặc trong menu để đổi ngôn ngữ.

Có thể mở thẳng `public/vi/index.html` hoặc `public/index.html`. Bản HTML dựng sẵn đã đi kèm ảnh, sơ đồ và video. Các liên kết đến tài liệu AWS và GitHub mở khi có Internet.

## cây thư mục

```text
AWS_Tuyen/
├── WORKSHOP.html
├── README.md
├── config.toml
├── archetypes/
├── content/
│   ├── _index.md và _index.vi.md
│   ├── 1_Worklog/
│   ├── 2_Proposal/
│   ├── 3_BlogsPosted/
│   ├── 4_EventParticipated/
│   ├── 5_Workshop/
│   ├── 6_Self_evaluation/
│   └── 7_Feedback/
├── i18n/
├── layouts/
├── static/
│   ├── images/
│   ├── lab_frontend_static/
│   └── videos/
├── themes/hugo_theme_learn/
├── scripts/
└── public/
```

## sửa và dựng lại

Sửa `_index.vi.md` cho tiếng Việt hoặc `_index.md` cho tiếng Anh tại mục tương ứng. Theme đã có trong thư mục mã nguồn. Dựng và xem thử với Hugo 0.134.3.

```powershell
hugo server
```

Trên máy có Hugo và Python 3, chạy hai lệnh sau để dựng lại bản mở trực tiếp.

```powershell
hugo --cleanDestinationDir
py -3 scripts/make_offline.py
```

Dùng `python` hoặc `python3` nếu đó là lệnh Python trên máy. Có thể đặt địa chỉ website qua `hugo --baseURL <địa-chỉ>` khi chuẩn bị bản triển khai qua HTTP. Khi dựng bản mở trực tiếp, dùng `baseURL` trong `config.toml`.

## bài thực hành

Mã HTML/CSS, hai script kiểm tra, mẫu CloudFormation, kết quả cục bộ và sơ đồ draw.io nằm trong `static/lab_frontend_static/`. Nhật ký dừng ở 27/11/2026. Bài lab được triển khai và kiểm thử trên AWS ở Sydney ngày 29/11/2026. Mục 5.5 có kết quả cục bộ, ba mã HTTP trên AWS và hai ảnh minh chứng.

