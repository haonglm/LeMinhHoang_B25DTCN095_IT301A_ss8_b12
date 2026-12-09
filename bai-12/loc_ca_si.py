"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def _chuan_hoa_ca_si(self, artist):
        """Xóa khoảng trắng hai đầu và viết hoa chữ cái đầu mỗi từ."""
        return artist.strip().title()

    def _trich_ten_ca_si(self, song_value):
        """Lấy tên ca sĩ (phần thứ ba khi tách theo ' - ') và chuẩn hóa."""
        cac_phan = song_value.split(" - ")
        if len(cac_phan) < 3:
            return ""
        return cac_phan[2].strip().title()

    def add_song(self, code, title, artist):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        ma_bai = code.strip().upper()
        ten_bai = title.strip()
        ten_ca_si = self._chuan_hoa_ca_si(artist)
        chuoi_bai = f"{ma_bai} - {ten_bai} - {ten_ca_si}"

        node_moi = Node(chuoi_bai)
        # Nối trực tiếp vào cuối danh sách trong O(1)
        if self.tail is None:
            self.head = node_moi
            self.tail = node_moi
        else:
            self.tail.next = node_moi
            self.tail = node_moi

        self.size += 1
        return f"Đã thêm: {chuoi_bai}"

    def count_by_artist(self, artist):
        """Trả về số bài của ca sĩ artist trong danh sách phát (xem đề, mục 2.2)."""
        ca_si_muc_tieu = self._chuan_hoa_ca_si(artist)
        so_bai = 0
        hien_tai = self.head
        while hien_tai is not None:
            if self._trich_ten_ca_si(hien_tai.value) == ca_si_muc_tieu:
                so_bai += 1
            hien_tai = hien_tai.next
        return so_bai

    def remove_by_artist(self, artist):
        """Bỏ mọi bài của ca sĩ artist. Trả về thông báo (xem đề, mục 2.3)."""
        ca_si_muc_tieu = self._chuan_hoa_ca_si(artist)
        so_bai_da_bo = 0

        # Bước 1: Gỡ toàn bộ các node ở đầu danh sách (kể cả khi đứng liền nhau)
        while self.head is not None and self._trich_ten_ca_si(self.head.value) == ca_si_muc_tieu:
            node_cu = self.head
            self.head = self.head.next
            node_cu.next = None
            so_bai_da_bo += 1

        # Nếu gỡ hết hoặc danh sách ban đầu rỗng
        if self.head is None:
            self.tail = None
            self.size = 0
            if so_bai_da_bo == 0:
                return f"Không có bài nào của {ca_si_muc_tieu}."
            return f"Đã bỏ {so_bai_da_bo} bài của {ca_si_muc_tieu}."

        # Bước 2: Duyệt phần còn lại; prev luôn trỏ node hợp lệ gần nhất, cur trỏ node đang kiểm tra
        prev = self.head
        cur = self.head.next

        while cur is not None:
            if self._trich_ten_ca_si(cur.value) == ca_si_muc_tieu:
                # Bỏ qua node cur: nối thẳng prev.next tới cur.next; KHÔNG dời prev vì cur.next chưa xét
                node_ke_tiep = cur.next
                prev.next = node_ke_tiep
                cur.next = None
                so_bai_da_bo += 1
                cur = node_ke_tiep
            else:
                # Giữ lại node cur và tiến cả prev lẫn cur
                prev = cur
                cur = cur.next

        # Cập nhật lại tail là node cuối cùng còn giữ lại và cắt liên kết thừa sau tail
        self.tail = prev
        self.tail.next = None
        self.size -= so_bai_da_bo

        if so_bai_da_bo == 0:
            return f"Không có bài nào của {ca_si_muc_tieu}."
        return f"Đã bỏ {so_bai_da_bo} bài của {ca_si_muc_tieu}."

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        ket_qua = []
        so_thu_tu = 1
        hien_tai = self.head
        while hien_tai is not None:
            ket_qua.append(f"{so_thu_tu}. {hien_tai.value}")
            so_thu_tu += 1
            hien_tai = hien_tai.next
        return ket_qua


if __name__ == "__main__":
    playlist = ArtistPlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))
    for line in playlist.to_lines():
        print(line)