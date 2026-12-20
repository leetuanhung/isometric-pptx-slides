# Viết cảnh trong scenes.js

Mỗi cảnh: `tên: { w, h, entities, links, flows }`. `w`, `h` tính bằng điểm trên slide 960×540, nên chữ trong hình giữ đúng cỡ.

| Chỗ đặt | Kích thước | Gọi trong deck.py |
|---|---|---|
| Bìa, kết | 470×400 | `D.cover(..., scene="ten")` |
| Ngang toàn slide | 888×222 | `s.scene("ten", 36, 84)` |
| Hai cảnh cạnh nhau | 435×262 | x = 36 và 489, y = 84 |
| Ba cảnh cạnh nhau | 284×212 | x = 36, 338, 640 |
| Cao, cạnh cột chữ | 440×396 hoặc 530×396 | `s.scene("ten", 484, 92)` |

## Tọa độ

`(x, y)` là ô trên mặt sàn. **+x đi sang phải và xuống, +y đi sang phải và lên.** Vì vậy:
- `(n, n)`: hàng ngang từ trái sang phải. Cách nhau 6 ô là vừa cho cảnh 888.
- `(0, 11)`, `(0, 22)`: chéo lên bên phải. `(11, 0)`: chéo xuống bên phải.
- `(-a, a)`: thẳng lên trên.

Cảnh tự co để vừa khung. Vật càng xa nhau, hình càng nhỏ; công cụ báo khi dưới 70%. Cảnh nhỏ nên có 2–3 vật, cảnh ngang tối đa 5–6.

## Vật thể

```js
F(x, y, who, 'Nhãn', icon, opts)          // người
B(x, y, 'tên in trên mặt', icon, tone, opts) // khối lục giác: tiến trình, bước, dịch vụ
P(prop, x, y, 'Nhãn', icon, opts)         // đồ vật
{ type: 'zone', x0, x1, y0, y1, tone, label, labelAt: 'front' } // vùng trên sàn
```

- `who`: `alice` teal, `bob` cam, `eve` tím, `mallory` đỏ trùm đầu (kẻ tấn công), `carol`, `analyst`, `admin`, `neutral`, `bot`
- `tone`: stone, slate, blue, green, red, orange, amber, gold, violet, teal, cyan, olive, sand

| `prop` | Dùng cho | Tùy chọn |
|---|---|---|
| `monitor` | Máy tính, máy ảo | `screen: { title, lines: [], tone }` |
| `window` | Trang web, dòng lệnh | `bar`, `barTone`, `lines: []` |
| `doc` | File | `ext: '.json'`, `tone` |
| `rack` | Máy chủ | `n` số tủ |
| `tower` | Tổ chức, tòa nhà | |
| `store` | Cơ sở dữ liệu | `tone` |
| `cabinet` | Nhật ký, bảng tra | `drawers: [{ label, tone, open }]` |
| `gate` | Bộ lọc, tường lửa, detector | `sign`, `state: 'ok' \| 'alert'` |
| `camera` | Giám sát, thu log | |
| `brick` | Thư viện, module | `text`, `tone` |
| `siren` | Cảnh báo | `on: true` |
| `safe` | Khóa, snapshot, dữ liệu niêm phong | `tone`, `sealed: false` |

Tùy chọn chung: `tags: [tag('chữ', 'red')]` thẻ trên đầu, `badge: bad` hoặc `ok`, `halo: 'red'`, `dim: true`. Nhãn `null` để bỏ nhãn. Tên icon: xem `tool/engine/icons.js`.

## Đường nối và gói tin

```js
links: { a: { from: 'u', to: 'r', label: '1', at: .5, tone: 'green' } }
flows: [go(['a', 'b'], 'attack', .25)]   // chạy liên tục qua a rồi b
```

- `style`: `infected` (đỏ, đứt nét), `dashed` (quan sát), `cut` (bị chặn)
- Nhãn đường nối nên dưới 14 ký tự. `at` từ 0 đến 1 để dời nhãn.
- Loại gói: `msg`, `sealed` (an toàn), `attack`, `event` (kèm số: `go(['a'], 'event', .5, '1')`), `alert` (`glyph: 'bell'`)
- Gói tin phải có link nối liền nhau, và `at` là vị trí trong ảnh tĩnh; chọn chỗ không trùng nhãn.

## Lỗi hay gặp

| Hiện tượng | Cách sửa |
|---|---|
| Nhãn đè nhãn | Giãn hai vật theo hướng `(n, n)`, rút chữ, đổi `at` |
| Thẻ `tags` che vật phía sau | Dời vật phía sau, hoặc bỏ nhãn của nó bằng `null` |
| Hình bé, nhiều khoảng trống | Giảm khoảng cách, bỏ `zone` quá rộng |
| Chữ trên khối bị tràn | Xuống dòng bằng `\n`, tối đa 2 dòng |
