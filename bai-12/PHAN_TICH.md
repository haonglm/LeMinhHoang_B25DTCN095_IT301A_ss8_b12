# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title, artist)` | `code: str`, `title: str`, `artist: str` | Chuỗi `"Đã thêm: <MÃ_BÀI> - <TÊN_BÀI> - <CA_SĨ>"` (nối vào cuối trong `O(1)`, tăng `size`) | Chuẩn hóa khoảng trắng, `upper()` mã bài, `title()` tên ca sĩ; thêm vào danh sách rỗng hoặc sau khi xóa hết đều cập nhật đúng `head`, `tail`, `size` |
| `count_by_artist(artist)` | `artist: str` | `int` — số bài thuộc ca sĩ đó (vd 6 bài mẫu -> `3` cho `"Hoàng Lan"`) | Không phân biệt hoa/thường/khoảng trắng hai đầu (`" HOÀNG LAN "`, `"hoàng lan"`); không có bài hoặc danh sách rỗng -> `0` |
| `remove_by_artist(artist)` | `artist: str` | Chuỗi `"Đã bỏ <k> bài của <Ca Sĩ>."` (gỡ trong một lượt duyệt `O(n)`, giữ nguyên thứ tự bài còn lại) | Tên viết lộn xộn -> chuẩn hóa; nhiều bài liền nhau ở đầu/giữa/cuối đều bị gỡ hết; gỡ cuối -> `tail` lùi đúng rồi `add_song` nối sau `tail`; gỡ hết -> `head = None`, `tail = None`, `size = 0`, trả `"Đã bỏ 2 bài của Hoàng Lan."`; không có bài/rỗng -> `"Không có bài nào của <Ca Sĩ>."` |
| `to_lines()` | Không tham số | `list[str]` đánh số từ `1` (vd `"1. ZM003 - Đường về nhà - Minh Khôi"`) | Danh sách rỗng -> `["Danh sách phát đang trống."]` |

## 2. Giải pháp cho remove_by_artist

- Node cần giữ khi duyệt: giữ `prev` (node hợp lệ gần nhất phía trước) và `cur` (node hiện tại đang xét) để khi gỡ `cur` ta nối thẳng `prev.next = cur.next`.
- Sau khi gỡ một node, con trỏ duyệt có bước tiếp không? Vì sao? Khi gỡ `cur`, ta nối `prev.next = cur.next` và chuyển `cur` sang node kế tiếp **nhưng không dời `prev`**, vì node kế tiếp chưa được kiểm tra và có thể cũng thuộc ca sĩ cần bỏ; chỉ khi **giữ** `cur` thì mới tiến cả `prev` và `cur`. Ở phần đầu danh sách, gỡ `head` rồi lặp kiểm tra `head` mới cho tới khi `head` không khớp.
- Cách xử lý các bài ở đầu danh sách: dùng vòng `while` gỡ liên tục các node ở đầu danh sách khớp ca sĩ mục tiêu (`self.head = self.head.next`); nếu sau đó `self.head is None` thì đặt `self.tail = None`, `self.size = 0` và trả thông báo.
- Nơi xác định lại `tail`: sau vòng lặp duyệt phần còn lại (khi danh sách không rỗng), đặt `self.tail = prev`, gán `self.tail.next = None` và cập nhật `self.size -= removed`.

## 3. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ sáu bài

Danh sách đầu: `ZM001 (Hoàng Lan) -> ZM002 (Hoàng Lan) -> ZM003 (Minh Khôi) -> ZM004 (Hoàng Lan) -> ZM005 (Thu An) -> ZM006 (Thu An)` (tên chuẩn hóa mục tiêu: `"Hoàng Lan"`).

| Bước | Con trỏ duyệt đang ở | Node đang xét | Gỡ hay giữ | Danh sách sau bước này |
|---|---|---|---|---|
| 1 | `head` (gỡ đầu) | `ZM001` (Hoàng Lan) | Gỡ (`head -> ZM002`) | `ZM002 -> ZM003 -> ZM004 -> ZM005 -> ZM006` |
| 2 | `head` (gỡ đầu) | `ZM002` (Hoàng Lan) | Gỡ (`head -> ZM003`) | `ZM003 -> ZM004 -> ZM005 -> ZM006` |
| 3 | `prev = ZM003`, `cur = ZM004` | `ZM004` (Hoàng Lan) | Gỡ (`ZM003.next = ZM005`, `cur -> ZM005`) | `ZM003 -> ZM005 -> ZM006` |
| 4 | `prev = ZM003`, `cur = ZM005` | `ZM005` (Thu An) | Giữ (`prev -> ZM005`, `cur -> ZM006`) | `ZM003 -> ZM005 -> ZM006` |
| 5 | `prev = ZM005`, `cur = ZM006` | `ZM006` (Thu An) | Giữ (`prev -> ZM006`, `cur -> None`, kết thúc; `tail = ZM006`) | `ZM003 -> ZM005 -> ZM006` |

## 4. Mã giả của remove_by_artist

```text
ham remove_by_artist(artist):
    target <- chuan_hoa(artist)
    removed <- 0

    while head is not None va ca_si(head.value) == target:
        tmp <- head
        head <- head.next
        tmp.next <- None
        removed <- removed + 1

    if head is None:
        tail <- None
        size <- 0
        if removed == 0:
            tra ve "Không có bài nào của " + target + "."
        tra ve "Đã bỏ " + str(removed) + " bài của " + target + "."

    prev <- head
    cur <- head.next
    while cur is not None:
        if ca_si(cur.value) == target:
            nxt <- cur.next
            prev.next <- nxt
            cur.next <- None
            removed <- removed + 1
            cur <- nxt
        else:
            prev <- cur
            cur <- cur.next

    tail <- prev
    tail.next <- None
    size <- size - removed

    if removed == 0:
        tra ve "Không có bài nào của " + target + "."
    tra ve "Đã bỏ " + str(removed) + " bài của " + target + "."
```

## 5. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | `O(1)` | Nối node mới trực tiếp vào `self.tail` và tăng `self.size` |
| `count_by_artist` | `O(n)` | Duyệt một lượt từ `head` đến hết danh sách |
| `remove_by_artist` | `O(n)` | Gỡ tất cả bài khớp ca sĩ trong một lần duyệt qua `n` node |
| `to_lines` | `O(n)` | Duyệt qua `n` node để ghép danh sách dòng đánh số từ `1` |

Cách "tìm và bỏ một bài" lặp lại nhiều lần tốn `O(k * n)` (hoặc `O(n^2)` nếu bỏ tới `n` bài từng bài một trên danh sách `n` bài), vì mỗi lần tìm và gỡ một bài trên danh sách liên kết đơn có thể phải duyệt tới `O(n)` node.
