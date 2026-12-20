"""Nội dung slide. Chạy ./build.sh để dựng. Bộ mẫu này có đủ các kiểu slide thường dùng: giữ kiểu cần, thay nội dung."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "tool"))
from kit import MUTED, Deck

NHOM, GVHD, NGAY = "[Tên sinh viên · MSSV]", "[Tên giảng viên]", "[Ngày báo cáo]"
D = Deck("DNS hoạt động ra sao", parts={"A": ("A · Cơ chế", "amber"), "B": ("B · Rủi ro", "red"), "C": ("C · Phòng thủ", "green")})

# Bìa
D.cover("DNS: từ tên miền đến địa chỉ", "Em chào thầy cô và các bạn. Hôm nay em trình bày cách DNS đổi tên miền thành địa chỉ IP, điều gì xảy ra khi câu trả lời bị làm giả, và cách kiểm tra.",
        kicker="Bộ mẫu · Isometric slides", lines=[f"Thực hiện: **{NHOM}**", f"Hướng dẫn: **{GVHD}**", NGAY], scene="bia")

# Luồng ngang + hàng thẻ
s = D.slide("A", "Một câu hỏi đi qua bốn chặng", "Khi gõ một tên miền, trình duyệt chưa biết phải nối tới đâu.\nBước 1, nó hỏi resolver. Nếu resolver không nhớ sẵn, bước 2 nó hỏi máy chủ root. Bước 3, root chỉ sang máy chủ quản lý đuôi .vn. Bước 4, máy chủ của chính miền đó trả về địa chỉ.", "Nguồn: RFC 1034, RFC 1035")
s.scene("luong", 36, 84)
s.cards(324, 170, [("Luồng hoạt động", ["**1** Hỏi resolver", "**2** Resolver hỏi root", "**3** Root chỉ sang `.vn`", "**4** Máy chủ miền trả lời"], "blue"),
                   ("Điều kiện cần", ["Resolver truy cập được Internet", "Tên miền đã được đăng ký"], "amber"),
                   ("Giới hạn", ["DNS gốc không có chữ ký", "Câu trả lời được nhớ theo TTL"], "red")])

# So sánh hai bên, bên phải chờ bấm chuột
s = D.slide("B", "Cùng tên miền, hai đích khác nhau", "Bên trái, resolver giữ bản ghi đúng nên người dùng tới trang thật.\nBấm để hiện bên phải. Bản ghi đã bị đổi. Người dùng vẫn gõ đúng tên miền, thanh địa chỉ vẫn đúng tên, nhưng đích đến là trang giả.")
s.scene("that", 36, 84)
s.text(36, 354, 435, 46, "**Bình thường:** bản ghi đúng dẫn tới máy chủ thật.", 13.5)
s.click()
s.scene("gia", 489, 84)
s.text(489, 354, 435, 46, "**Bị đầu độc:** tên miền vẫn đúng. {red:Đích đến đã khác.}", 13.5)
s.note_card(36, 412, 888, 74, "DNS cache poisoning là việc đưa một bản ghi sai vào bộ nhớ của resolver. Mọi người dùng chung resolver đó đều nhận câu trả lời sai cho đến khi hết TTL.", 13.5)

# Chữ bên trái, hình cao bên phải
s = D.slide("C", "DNSSEC thêm chữ ký cho câu trả lời", "DNSSEC không mã hóa câu hỏi. Nó thêm chữ ký để resolver kiểm tra câu trả lời có bị sửa hay không.\nMáy chủ miền ký bản ghi bằng khóa riêng. Resolver dùng khóa công khai để kiểm tra. Chữ ký sai thì bỏ câu trả lời.", "Nguồn: RFC 4033")
s.text(36, 92, 420, 250, ["Máy chủ miền **ký** từng nhóm bản ghi", "+ Resolver **kiểm tra chữ ký** trước khi dùng", "! Không mã hóa: người nghe lén vẫn thấy tên miền", "? Mỗi cấp xác nhận khóa của cấp dưới, tạo thành `chuỗi tin cậy`"], 15, mark=18, gap=12)
s.titled(36, 372, 420, 116, "Giới hạn", ["~ Phải bật ở cả miền lẫn resolver", "Không chống được trang giả dùng tên gần giống"], "amber", 13.5, mark=15, gap=4)
s.scene("dnssec", 484, 92)

# Khung mã + bảng
s = D.slide("C", "Đọc một câu trả lời DNS", "Đây là một câu trả lời mẫu, dùng tên miền và địa chỉ dành cho tài liệu.\nCờ ad nghĩa là resolver đã kiểm tra chữ ký. Số 3600 là TTL, tính bằng giây.", "Ví dụ minh họa, dùng tên miền dành riêng cho tài liệu")
s.code(36, 92, 460, 230, [[("$ dig +dnssec example.com", "green")], "", [("flags:", "blue"), (" qr rd ra ", ""), ("ad", "amber")], "", [("example.com.", "blue"), (" 3600 IN A ", ""), ("192.0.2.10", "red")], [("example.com.", "blue"), (" 3600 IN RRSIG A 13 …", "dim")]], 14)
s.table(516, 92, [116, 292], [["Trường", "Trả lời câu hỏi"], ["flags: ad", "Chữ ký đã được kiểm tra chưa?"], ["3600", "Được nhớ trong bao lâu (giây)?"], ["A", "Đây là loại bản ghi nào?"], ["192.0.2.10", "Phải nối tới đâu?"]], 13.5, 12)
s.note_card(36, 352, 888, 76, "**Vì sao cần TTL?** Resolver không hỏi lại mỗi lần, nên nhanh hơn. Đổi lại, một bản ghi sai cũng được nhớ trong suốt thời gian đó.", 15)

# Biểu đồ + số lớn
s = D.slide("C", "Đo lường: trình bày số liệu kèm giới hạn", "Slide này cho thấy cách trình bày số liệu. Các số ở đây là số giả định để minh họa bố cục, không phải kết quả đo.", "Số liệu giả định, chỉ để minh họa bố cục")
s.chart(36, 88, 436, 300, "Tỷ lệ phát hiện (số giả định)", ["Bản 1 (8/20)", "Bản 2 (13/20)", "Bản 3 (17/20)"], [("Tỷ lệ", (.4, .65, .85))], ["red", "amber", "green"])
s.stat(488, 88, 210, 140, "17/20", "ca được phát hiện (giả định)", "green")
s.stat(714, 88, 210, 140, "3/30", "ca báo nhầm (giả định)", "amber")
s.titled(488, 248, 436, 140, "Cách đọc", ["Luôn ghi **tử số / mẫu số**, không chỉ phần trăm", "Mẫu nhỏ thì nêu khoảng tin cậy", "Chưa đạt mục tiêu thì nói chưa đạt"], "blue", 13, mark=15, gap=4)
s.text(36, 410, 888, 70, ["+ Mỗi biểu đồ chỉ trả lời một câu hỏi", "! Không ghép các bộ dữ liệu khác nhau thành một đường tăng"], 14, mark=16, gap=6)

# Kết
D.cover("Cảm ơn thầy cô và các bạn", "Cảm ơn thầy cô và các bạn đã lắng nghe. Em sẵn sàng trả lời câu hỏi.", lines=["Sẵn sàng trả lời câu hỏi."], scene="bia")

# Dự phòng: không tính vào thời gian
s = D.slide("+", "Yêu cầu và minh chứng", "Dùng khi được hỏi minh chứng nằm ở đâu.")
s.table(36, 90, [250, 498, 140], [["Yêu cầu", "Minh chứng", "Slide"], ["Giải thích cơ chế", "Luồng bốn chặng, RFC 1034", "2"], ["Nêu rủi ro", "So sánh bản ghi đúng và sai", "3"], ["Đề xuất phòng thủ", "DNSSEC, cách đọc câu trả lời", "4 – 5"]], 14, 10, center=(2,))
s.text(36, 300, 888, 40, "Bảng này giúp mở đúng slide khi trả lời câu hỏi.", 13, MUTED)

D.save("slide")
