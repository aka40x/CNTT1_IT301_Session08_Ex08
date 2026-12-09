from trinh_phat import Player


def make_player(*codes):
    player = Player()
    for code in codes:
        player.add_last(code)
    return player


def test_play_first_va_danh_sach_rong():
    player = make_player("ZM001", "ZM002")
    assert player.play_first() == "Đang phát: ZM001"
    assert player.current is player.head
    empty = Player()
    assert empty.play_first() == "Danh sách phát đang trống."
    assert empty.current is None


def test_next_song_di_theo_next():
    player = make_player("ZM001", "ZM002", "ZM003")
    player.play_first()
    assert player.next_song() == "Đang phát: ZM002"
    assert player.next_song() == "Đang phát: ZM003"


def test_prev_song_di_theo_prev():
    player = make_player("ZM001", "ZM002", "ZM003")
    player.play_first()
    player.next_song()
    assert player.prev_song() == "Đang phát: ZM001"


def test_bien_giu_nguyen_bai_dang_phat():
    player = make_player("ZM001", "ZM002")
    player.play_first()
    assert player.prev_song() == "Đã ở bài đầu, không thể lùi."
    assert player.current.value == "ZM001"
    player.next_song()
    assert player.next_song() == "Đã ở bài cuối, không thể chuyển tiếp."
    assert player.next_song() == "Đã ở bài cuối, không thể chuyển tiếp."
    assert player.current.value == "ZM002"
    assert player.prev_song() == "Đang phát: ZM001"


def test_chua_phat_bai_nao():
    player = make_player("ZM001")
    assert player.next_song() == "Chưa phát bài nào."
    assert player.prev_song() == "Chưa phát bài nào."
    assert player.current is None
    empty = Player()
    assert empty.next_song() == "Chưa phát bài nào."
    assert empty.prev_song() == "Chưa phát bài nào."
