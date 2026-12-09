# PHÂN TÍCH LỖI `Player` (ZING MP3)

## 1. `current` sau `play_first()` và `next_song()`; lỗi của `prev_song()`

Danh sách: `ZM001 <-> ZM002 <-> ZM003`.

| Lệnh | `current` sau lệnh |
|---|---|
| `play_first()` | node **ZM001** (`current = head`) |
| `next_song()` | node **ZM002** (`current = current.next`) |

`prev_song()` của mã hiện tại do chép nguyên `next_song` nên chạy `self.current = self.current.next`: dời `current` theo liên kết **`next`** từ ZM002 sang **ZM003**. Vì vậy bấm "Bài trước" lại ra `Đang phát: ZM003` (dòng thứ ba sai trong kết quả Console).

**Sửa:** đổi dòng `self.current = self.current.next` trong `prev_song` thành `self.current = self.current.prev`.

## 2. Lần bấm "Bài trước" thứ hai của mã hiện tại

Lúc này `current` đang ở **ZM003** (bài cuối), nên `current.next` là `None`. Sau lệnh gán `self.current = self.current.next`, **`current` bằng `None`**. Dòng `return "Đang phát: " + self.current.value` truy cập `.value` của `None` nên Python báo `AttributeError: 'NoneType' object has no attribute 'value'`.

Sau lỗi đó, trình phát **không còn biết bài đang phát là bài nào**: `current` đã bị ghi đè bằng `None` và không còn biến nào giữ node ZM003 (chỉ có thể suy ra lại từ `tail` hoặc `head`, nhưng không biết người nghe đang ở đâu). Vì thế phải **kiểm tra biên trước khi dời `current`**: nếu dời trước rồi mới kiểm tra thì giá trị cũ đã mất, không thể "giữ nguyên bài đang phát" như đề yêu cầu. Kiểm tra trước thì khi không dời được, `current` không bị đụng tới.

## 3. Điều kiện nhận biết biên chỉ bằng `current`

- Đang ở **bài cuối**: `self.current.next is None`
- Đang ở **bài đầu**: `self.current.prev is None`

(Không cần `head`, `tail`; trước đó phải chắc `self.current is not None`.)

## 4. Trình phát mới mở

- `current` là `None` (`__init__` gán `None`).
- `next_song()` của mã hiện tại chạy `self.current = self.current.next` nên báo lỗi ở **dòng này**: `AttributeError: 'NoneType' object has no attribute 'next'` (chưa tới dòng `return`).
- Cách sửa: kiểm tra `if self.current is None: return "Chưa phát bài nào."` ở đầu cả `next_song` và `prev_song`.

## 5. `play_first()` khi danh sách chưa có bài

Danh sách rỗng thì `head` là `None`. Mã hiện tại gán `self.current = None` rồi dòng `return` gọi `self.current.value` nên báo `AttributeError`. Sửa: nếu `self.head is None` thì trả về `"Danh sách phát đang trống."` trước khi gán `current`.

## 6. Chạy tay mã đã sửa (kịch bản của đề)

| Lệnh | `current` trước | Kiểm tra | `current` sau | Trả về |
|---|---|---|---|---|
| `play_first` | None | head khác None | ZM001 | Đang phát: ZM001 |
| `next_song` | ZM001 | next khác None | ZM002 | Đang phát: ZM002 |
| `prev_song` | ZM002 | prev khác None | ZM001 | Đang phát: ZM001 |
| `prev_song` | ZM001 | prev là None | ZM001 (giữ) | Đã ở bài đầu, không thể lùi. |
| `next_song` | ZM001 | next khác None | ZM002 | Đang phát: ZM002 |
| `next_song` | ZM002 | next khác None | ZM003 | Đang phát: ZM003 |
| `next_song` | ZM003 | next là None | ZM003 (giữ) | Đã ở bài cuối, không thể chuyển tiếp. |
| `next_song` | ZM003 | next là None | ZM003 (giữ) | Đã ở bài cuối, không thể chuyển tiếp. |
| `new_player.next_song` | None | current là None | None | Chưa phát bài nào. |
| `new_player.play_first` | None | head là None | None | Danh sách phát đang trống. |

## 7. Chi phí mỗi lần bấm

- Danh sách liên kết **đôi**: mỗi lần bấm chỉ so sánh một liên kết và dời `current` một bước, tức **O(1)**, khoảng 1 bước dù danh sách có 3 hay 3.000 bài.
- Nếu là danh sách liên kết **đơn** (chỉ có `next`): node không biết node đứng trước, nên "Bài trước" phải duyệt từ `head` đến node ngay trước `current`. Mất tối đa **n − 1 bước**, tức **O(n)** (khoảng 2 bước với 3 bài, khoảng 2.999 bước với 3.000 bài). Đây là lý do cần `prev`.

## 8. Kết quả

`python trinh_phat.py` in đúng 11 dòng của đề; `pytest -q` báo 5 passed.
