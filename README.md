# FPT Play × Tetrate Enterprise Gateway

Một trang web tĩnh trình bày đánh giá đầu tư API Gateway cho FPT Play: Envoy Gateway OSS, TEG Community và TEG Enterprise (Tetrate v1.10.x). Trang có năm tab:

| Tab | Nguồn | Nội dung |
|---|---|---|
| Đánh giá đầu tư (`#danh-gia`) | `src/danh-gia.html` | 5 bài toán Enterprise giải quyết, giá trị, những gì không tự giải quyết, TCO/ROI, 4 phương án |
| Khác biệt ba phiên bản (`#khac-biet`) | `src/khac-biet.html` | Khác biệt thật giữa ba phiên bản: OSS không có, hay OSS làm được nhưng phải tự xây |
| Hỗ trợ & đàm phán (`#dam-phan`) | `src/dam-phan.html` | Quyền lợi chỉ có ở Enterprise, cải tiến Redis/Rate Limit, quy trình xử lý sự cố, hạng mục cần đàm phán với Tetrate, ba phương án báo giá |
| Tình huống sự cố (`#tinh-huong`) | `src/tinh-huong.html` | 85 tình huống đối chiếu tài liệu Tetrate: bản sửa đã có, nghĩa vụ vendor support, phần chưa xác nhận, SLA, vòng đời |
| So sánh & SLA (`#so-sanh`) | `src/so-sanh.html` | Bảng 4 lựa chọn có nguồn từng dòng, bảng thời gian phản hồi của Tetrate, đối chiếu hai hình infographic |

## Sửa nội dung

`index.html` (tiếng Việt) và `en.html` (tiếng Anh) là file sinh ra, đừng sửa tay. Bản tiếng Việt nằm trong `src/`, bản tiếng Anh trong `src/en/` cùng tên file; sửa nội dung thì sửa cả hai bản, rồi chạy:

```bash
python build.py
```

Script nhúng nguyên từng trang nguồn vào một `<iframe srcdoc>` trong `index.html`, nên CSS và JS của hai tab không đụng nhau. `khac-biet.html` ở gốc chỉ còn là trang chuyển hướng cho link cũ.

## Chạy

Mở trực tiếp `index.html` bằng trình duyệt, hoặc chạy server tĩnh:

```bash
python -m http.server 8000
```

rồi mở http://localhost:8000.

## Triển khai

GitHub Pages phục vụ nhánh `main`, thư mục gốc. Push lên `main` là trang tự cập nhật.

## Ghi chú

- Mọi thứ nằm trong một file `index.html` (CSS và JS nhúng sẵn), chỉ tải font từ Google Fonts. Không có mạng thì trang dùng font hệ thống.
- Số liệu TCO/ROI và số liệu sự cố là giả định minh họa, không phải báo giá Tetrate hay dữ liệu Production.
