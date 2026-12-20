# Viết slide trong deck.py

Slide rộng 960×540 điểm. Lề 36. Vùng nội dung: x từ 36 đến 924, y từ 84 đến 500. Chân slide ở y = 513.

```python
D = Deck("Tên file", parts={"A": ("A · Cơ chế", "amber")})
s = D.slide("A", "Tiêu đề là ý chính", "Lời nói đầy đủ…", "Nguồn: …")
D.save("ten-file")
```

- `""`: không có nhãn phần. `"+"`: slide dự phòng, không tính thời gian.
- Thời gian tính từ số chữ của ghi chú. Slide có video: thêm `seconds=<độ dài video + 15>`.
- Tiêu đề một dòng: khoảng 45 ký tự khi có nhãn phần.

## Thành phần

| Lệnh | Dùng khi |
|---|---|
| `s.scene(tên, x, y)` | Hình isometric, kèm gói tin chuyển động |
| `s.text(x, y, w, h, chữ, cỡ, mark=16, gap=8)` | Đoạn chữ; `mark` biến danh sách thành gạch đầu dòng |
| `s.cards(y, h, [(đầu, thân, màu)…])` | Hàng 2–4 thẻ bằng nhau |
| `s.titled(x, y, w, h, đầu, thân, màu, cỡ, mark=15)` | Một thẻ có tiêu đề |
| `s.note_card(x, y, w, h, chữ)` | Thẻ ghi chú, kết luận của slide |
| `s.stats(y, h, [(số, nhãn, màu)…])`, `s.stat(...)` | Con số lớn |
| `s.table(x, y, [độ rộng…], [hàng…], cỡ, đệm, tones={3: "green"}, center=(1, 2))` | Bảng; hàng đầu là tiêu đề |
| `s.code(x, y, w, h, dòng, cỡ)` | Khung mã; mỗi dòng là chuỗi hoặc danh sách `(chữ, màu)` với màu `"" dim red green blue amber` |
| `s.chart(x, y, w, h, tên, nhóm, [(chuỗi, giá_trị)], màu, top=1, percent=True)` | Biểu đồ cột; nhiều chuỗi thì `legend=True` |
| `s.video("demo.mp4")` | File trong `assets/`, mp4 H.264. Cao tối đa 400, giảm `w` nếu cần |
| `s.pill(x, y, w, h, chữ, màu)` | Nhãn nhỏ |

Màu thẻ: `paper red green blue amber violet`.

## Định dạng trong chữ

`**đậm**`, `` `mã` ``, `{red:chữ đỏ}`. Đầu dòng khi có `mark`: `!` đỏ, `+` xanh lá, `~` hổ phách, `?` xanh dương, không có gì là xám.

## Hiệu ứng

Mỗi lệnh vẽ hiện ra một lượt, theo thứ tự viết trong mã, tự chạy khi vào slide.
- `s.click()`: phần phía sau chờ bấm chuột. Chỉ dùng khi so sánh hoặc lật kết quả; nhiều quá sẽ khó nói.
- `with s.together():` gom nhiều lệnh thành một lượt.

## Bố cục gợi ý

| Ý cần nói | Bố cục |
|---|---|
| Quy trình, luồng | Cảnh 888×222 ở trên + `cards(324, 170, …)` |
| Trước và sau, đúng và sai | Hai cảnh 435×262, `click()` ở giữa, `note_card` bên dưới |
| Ba loại, ba lớp | Ba cảnh 284×212 + chữ bên dưới |
| Một cơ chế chính | Chữ bên trái, cảnh 440×396 bên phải |
| Minh chứng thật | `code` bên trái, `table` giải thích từng trường bên phải |
| Kết quả | `chart` + `stat`, kèm giới hạn bên dưới |
| Demo | `video` bên trái rộng 612, 3–5 ý ở x = 668 rộng 256 |

Không dùng cùng một bố cục quá hai slide liên tiếp. Chữ thân từ 12.5 trở lên; nếu phải nhỏ hơn thì cắt bớt chữ.
