---
name: isometric-pptx-slides
description: Build a PowerPoint (.pptx) deck in the "isometric lesson" style - warm paper background, ink outlines, hard-shadow cards, JetBrains Mono, hand-drawn isometric scenes (people, servers, files, gates, alarms) with packets that really move along the arrows in slideshow mode, editable text/tables/charts, speaker notes with timing, and embedded video. Use whenever the user wants slides or a .pptx that look like "isometric lesson site", "phong cách isometric", "slide giống web đồ án", "slide có gói tin chạy", "giống slide LOLBin", or wants to present a security, network, system or algorithm project (đồ án, seminar, bảo vệ, báo cáo môn học) to people who do not know it yet and asks for diagrams that explain how things flow - even if they only say "làm slide báo cáo đồ án" and no other slide style was named. Not for interactive websites (use isometric-lesson-site) and not for editing an existing .pptx made in another style.
---

# Isometric PPTX slides

Dựng file `.pptx` giải thích một hệ thống bằng hình isometric có chuyển động. Hình được vẽ bằng mã rồi chèn thành ảnh; **nhãn, chữ, bảng, biểu đồ là đối tượng gốc của PowerPoint**, người dùng sửa trực tiếp được.

`assets/template/` là một bộ slide chạy được ngay (chủ đề DNS, đủ các kiểu slide). Sao chép nó và thay nội dung, đừng viết lại từ đầu.

## Quy trình

### 1. Nắm đề bài
Đọc tài liệu của người dùng trước (báo cáo, README, kết quả đo). Chỉ hỏi những gì không tự tìm được:
- Trình bày bao lâu, cho ai nghe? (không rõ thì 15 phút, người nghe chưa biết đề tài)
- Có bảng chấm điểm không? Nếu có, nó quyết định cấu trúc: mỗi mục lớn thành một phần (`parts`), điểm càng cao thì càng nhiều slide.
- Mở bằng phần mềm nào, có video demo không?

### 2. Lập dàn ý trước khi viết mã
Mỗi slide một ý, tiêu đề **là chính ý đó** ("Cùng tên miền, hai đích khác nhau", không phải "Tấn công DNS"). Khung thường dùng:

1. Bìa → tóm tắt trong một phút → khái niệm cần biết trước → bài toán
2. Các phần chính, theo bảng chấm hoặc theo mạch: cơ chế → rủi ro → giải pháp → kết quả
3. Kết luận, gồm cả điều **chưa** làm được → cảm ơn
4. Dự phòng (`"+"`): bảng yêu cầu ↔ minh chứng, số liệu chi tiết, câu hỏi dễ gặp

Ước lượng khoảng một slide mỗi phút. Người nghe chưa biết đề tài, nên thuật ngữ phải được giải thích ở lần đầu xuất hiện.

### 3. Sao chép bộ mẫu
```bash
cp -r ~/.claude/skills/isometric-pptx-slides/assets/template <thư-mục-đích>
cd <thư-mục-đích> && ./build.sh
```
Chạy một lần trước khi sửa để biết máy đủ công cụ. Cần Chrome/Chromium, `python-pptx`, Pillow, font JetBrains Mono; `ffmpeg` nếu có video. Thiếu thứ gì thì `build.sh` báo; **hỏi người dùng trước khi tải hay cài**.

### 4. Viết cảnh và slide
- `scenes.js`: hình isometric → đọc `references/scenes.md`
- `deck.py`: nội dung → đọc `references/slides.md`

Giữ dàn nhân vật nhất quán giữa các slide: cùng một thứ thì cùng hình, cùng màu, cùng tên. Màu mang nghĩa cố định: đỏ là tấn công hoặc lỗi, xanh lá là an toàn hoặc đạt, hổ phách là đánh đổi hoặc giới hạn, xanh dương là thông tin.

### 5. Dựng và kiểm tra
`./build.sh` vẽ lại cảnh khi `scenes.js` đổi, dựng file, rồi kết xuất `preview/sheet-*.png`. Nó dừng và liệt kê `CẦN SỬA` khi chữ tràn, khối đè nhau, nhãn chồng nhau, hình bị thu quá nhỏ hoặc thiếu ghi chú. Sửa đến khi sạch.

Sau đó **mở và nhìn từng `sheet-*.png`**. Công cụ không thấy được: nhãn che mất hình vẽ, mũi tên đi sau vật khác, slide trống một nửa, gói tin nằm đúng chỗ nhãn (đổi `at`). Kiểm tra lại từng con số với tài liệu gốc.

### 6. Bàn giao
Nói ngắn gọn: đường dẫn file, thời lượng ước tính, những ô `[…]` cần điền, và điều chưa kiểm tra được. Bản xem trước là ảnh tĩnh nên **không chứng minh được hiệu ứng và video chạy**; nhắc người dùng bấm thử trong đúng phần mềm sẽ dùng.

## Nguyên tắc nội dung

- **Không bịa.** Số liệu phải có nguồn ở chân slide (`source`). Chưa có số thì để trống và nói ra; số trong bộ mẫu là giả định, phải thay hết.
- Ghi tử số và mẫu số (9/10), không chỉ phần trăm. Mẫu nhỏ thì nêu khoảng tin cậy. Không đạt mục tiêu thì viết "chưa đạt".
- Kết quả trên dữ liệu đã dùng để chỉnh sửa khác với kết quả trên dữ liệu mới; không trộn hai loại.
- Đề tài tấn công: chỉ giải thích cơ chế và luôn kèm phát hiện hoặc phòng thủ; demo dùng marker vô hại trong lab.
- Log, ảnh chụp và video thường lộ tên máy, tài khoản, IP. Xem chúng trước khi đưa vào và báo cho người dùng.
- Lời nói nằm trong ghi chú, viết như đang nói. Slide chỉ giữ ý chính.

## Chỉnh sửa về sau

File được ghi đè mỗi lần dựng. Nếu `.pptx` đang mở hoặc đã được sửa tay, công cụ tự ghi ra `<tên>-moi.pptx` thay vì mất phần sửa; hãy báo người dùng có hai file và phần sửa tay chưa được gộp.

| Muốn | Làm |
|---|---|
| Tắt hiệu ứng | `Deck(..., motion=False)` |
| Đổi tốc độ nói | `Deck(..., wpm=130)` |
| Vẽ lại toàn bộ hình | `./build.sh --scenes` |
| Slide tiếng Anh | `Deck(..., lang="en-US", backup="Backup")` |
