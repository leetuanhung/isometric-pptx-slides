# isometric-pptx-slides

Skill cho Claude Code, dùng để tạo file PowerPoint (`.pptx`) giải thích một hệ thống bằng **hình isometric có gói tin chạy dọc mũi tên**. Phù hợp với đồ án, seminar và báo cáo về an toàn thông tin, mạng, hệ thống hoặc thuật toán, nhất là khi người nghe chưa biết đề tài.

![Bốn slide trong bộ mẫu về DNS](docs/xem-truoc.png)

Xem thử: [examples/dns-mau.pptx](examples/dns-mau.pptx). Tải về và mở ở chế độ trình chiếu để thấy hiệu ứng.

## Có gì

- **Hình isometric vẽ bằng mã:** 12 loại đồ vật (máy chủ, file, cổng lọc, camera, còi báo...), nhân vật và khối tên.
- **Sửa được trong PowerPoint, WPS, OnlyOffice:** chữ, nhãn, bảng và biểu đồ là đối tượng gốc. Phần hình vẽ là ảnh.
- **Hiệu ứng gốc của PowerPoint:** gói tin di chuyển, nội dung hiện dần, có thể chờ bấm chuột.
- **Ghi chú lời nói** kèm ước tính thời lượng, slide dự phòng, chèn video.
- **Tự kiểm tra bố cục:** báo khi chữ tràn, khối hoặc nhãn đè nhau, hình quá nhỏ, thiếu ghi chú.
- **Không ghi đè phần sửa tay:** nếu file đã được sửa hoặc đang mở, bản mới được lưu thành `<tên>-moi.pptx`.

![Slide trình bày số liệu, dùng số giả định](docs/so-lieu.png)

## Cài đặt

```bash
git clone https://github.com/leetuanhung/isometric-pptx-slides.git ~/.claude/skills/isometric-pptx-slides
```

| Cần có | Để làm gì |
|---|---|
| Python 3.10+, `python-pptx`, `Pillow` | Dựng file PPTX |
| Chrome hoặc Chromium | Vẽ hình isometric |
| Font [JetBrains Mono](https://www.jetbrains.com/lp/mono/) | Giữ đúng bố cục, cần cả trên máy trình chiếu |
| OnlyOffice hoặc LibreOffice, `pdftoppm` | Ảnh xem trước, không bắt buộc |
| `ffmpeg` | Chỉ khi chèn video |

## Cách dùng

Trong Claude Code:

> /isometric-pptx-slides làm slide 15 phút về ARP spoofing, báo cáo nằm trong thư mục này

Hoặc dùng trực tiếp, không cần Claude:

```bash
cp -r ~/.claude/skills/isometric-pptx-slides/assets/template slide-cua-toi
cd slide-cua-toi
./build.sh
```

Sửa `scenes.js` (hình) và `deck.py` (nội dung) rồi chạy lại `./build.sh`. Kết quả là `slide.pptx` và ảnh trong `preview/`.

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `SKILL.md` | Quy trình và nguyên tắc nội dung cho Claude |
| `references/scenes.md` | Cách viết hình: tọa độ, vật thể, gói tin |
| `references/slides.md` | Cách viết slide: thành phần, bố cục, hiệu ứng |
| `assets/template/` | Bộ mẫu 8 slide và công cụ dựng |
| `examples/` | File PPTX dựng từ bộ mẫu |

## Giới hạn

- Mới chạy thử trên Linux. `build.sh` cần Bash.
- Ảnh xem trước là ảnh tĩnh; hiệu ứng và video phải thử trong phần mềm sẽ trình chiếu.
- Hình isometric không sửa được trong PowerPoint, phải sửa `scenes.js` rồi dựng lại.
- Số liệu trong bộ mẫu là giả định, chỉ để minh họa bố cục.

Phong cách hình lấy cảm hứng từ [Well-Kept Secrets](https://well-kept-secrets.vercel.app) của Dilum Sanjaya. Hình vẽ, mã và nội dung được viết riêng.
