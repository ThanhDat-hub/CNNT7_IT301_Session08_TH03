# PHÂN TÍCH VÀ THIẾT KẾ
## CellphoneS Pre-order CLI

## 1. Phân tích bài toán

CellphoneS cần quản lý danh sách khách đặt cọc điện thoại theo thứ tự. Nhân viên có thể thêm khách mới vào cuối, chèn khách ưu tiên vào vị trí bất kỳ, hủy suất theo vị trí và xem danh sách theo từng trang 3 khách.

Chương trình sử dụng **danh sách liên kết đơn** gồm hai con trỏ:

- `head`: trỏ đến node đầu tiên.
- `tail`: trỏ đến node cuối cùng.
- Mỗi node chứa mã khách và con trỏ `next` đến node tiếp theo.

Vị trí người dùng nhập bắt đầu từ 1, còn chỉ số trong chương trình bắt đầu từ 0. Các phương thức quản lý danh sách không dùng list Python để lưu danh sách khách.

## 2. Input và Output của từng chức năng

### 2.1. Xem danh sách

**Input:** Chọn xem toàn bộ hoặc một trang. Nếu xem trang, nhập vị trí bắt đầu.

**Output:**
- Toàn bộ: chuỗi từ `to_text()` và `Tổng: <n> khách`.
- Một trang: tối đa 3 dòng, mỗi dòng gồm vị trí và mã khách.

**Trường hợp đặc biệt:**
- Menu phụ không hợp lệ: `Lựa chọn không hợp lệ.`
- Vị trí không phải số nguyên: `Vị trí phải là số nguyên`.
- Vị trí ngoài phạm vi: `Vị trí phải từ 1 đến <số khách hiện tại>`.
- Trang cuối có thể chỉ còn 1 hoặc 2 khách.

### 2.2. Khách đặt cọc

**Input:** Mã khách, ví dụ `kh106`.

**Xử lý:** Chuẩn hóa mã (bỏ khoảng trắng, viết hoa), kiểm tra định dạng, kiểm tra trùng, sau đó thêm node vào cuối.

**Output:** `Đã nhận cọc của KH106, vị trí 6.`

**Lỗi:**
- Mã sai dạng: `Mã khách phải có dạng KH và 3 chữ số`.
- Mã trùng: `Khách KH102 đã có trong danh sách`.

### 2.3. Chèn khách ưu tiên

**Input:** Mã khách và vị trí cần chèn.

**Xử lý:** Kiểm tra mã trước, kiểm tra vị trí từ 1 đến n + 1, đổi vị trí người dùng sang chỉ số nội bộ bằng cách trừ 1, rồi chèn node.

**Output:** `Đã chèn KH200 vào vị trí 1.`

**Lỗi:** Mã sai/trùng; vị trí không phải số nguyên; vị trí ngoài giới hạn.

### 2.4. Hủy suất theo vị trí

**Input:** Vị trí cần hủy.

**Xử lý:** Nếu danh sách rỗng thì báo lỗi. Nếu không, kiểm tra vị trí từ 1 đến n, xóa node tương ứng và cập nhật con trỏ.

**Output:** `Đã hủy suất của KH201 (vị trí 8).`

**Lỗi:**
- Danh sách rỗng: `Danh sách đặt cọc đang trống`.
- Vị trí không phải số nguyên hoặc ngoài phạm vi: báo đúng thông báo quy định.

### 2.5. Thoát

Khi chọn 5, in `Đã lưu danh sách đặt cọc. Tạm biệt!` và kết thúc vòng lặp.

## 3. Luồng xử lý (mã giả)

```text
Tạo danh sách mẫu KH101 đến KH105
Lặp:
    Hiển thị menu chính
    Nhập lựa chọn
    Nếu lựa chọn 1:
        Hiển thị menu xem
        Nếu xem toàn bộ: in danh sách và tổng số khách
        Nếu xem trang: nhập vị trí, kiểm tra, in tối đa 3 khách
        Nếu lựa chọn khác: báo không hợp lệ
    Nếu lựa chọn 2:
        Nhập mã, kiểm tra, thêm cuối, in vị trí mới
    Nếu lựa chọn 3:
        Nhập mã, kiểm tra mã trước
        Nhập vị trí, kiểm tra, chèn node
    Nếu lựa chọn 4:
        Nhập vị trí, kiểm tra, hủy node
    Nếu lựa chọn 5:
        In lời chào tạm biệt và kết thúc
    Nếu lựa chọn khác:
        Báo lựa chọn không hợp lệ
```

## 4. Sơ đồ con trỏ

Danh sách ban đầu:

```text
head
 |
 v
[A] -> [B] -> [C] -> [D] -> None
                         ^
                         |
                        tail
```

### 4.1. Chèn vào vị trí 1

Chèn node X vào đầu:

```text
Trước: head -> [A] -> [B] -> [C] -> None
Sau:   head -> [X] -> [A] -> [B] -> [C] -> None
```

Thao tác:
- `X.next = head`
- `head = X`
- `tail` giữ nguyên.
- Nếu danh sách rỗng, `head` và `tail` cùng trỏ đến X.

### 4.2. Chèn vào giữa

Chèn X giữa B và C:

```text
Trước: [A] -> [B] -> [C] -> [D] -> None
Sau:   [A] -> [B] -> [X] -> [C] -> [D] -> None
```

Thao tác:
- Tìm node B đứng trước vị trí cần chèn.
- `X.next = B.next`
- `B.next = X`
- `head` và `tail` không đổi.

### 4.3. Chèn vào vị trí n + 1

Chèn X vào cuối:

```text
Trước: head -> [A] -> [B] -> [C] -> None
                              ^
                             tail

Sau:   head -> [A] -> [B] -> [C] -> [X] -> None
                                     ^
                                    tail
```

Thao tác:
- `X.next = None`
- `tail.next = X`
- `tail = X`

### 4.4. Hủy vị trí n

Xóa node D ở cuối:

```text
Trước: head -> [A] -> [B] -> [C] -> [D] -> None
                                            ^
                                           tail

Sau:   head -> [A] -> [B] -> [C] -> None
                                     ^
                                    tail
```

Thao tác:
- Tìm node C đứng trước D.
- `C.next = D.next`
- `tail = C`
- Nếu xóa node cuối cùng, đặt cả `head` và `tail` bằng `None`.

## 5. Số node cần đi qua

Gọi n là số node và k là vị trí người dùng nhập (đếm từ 1).

- `get(k - 1)`: đi qua tối đa k node để đến node cần lấy.
- `insert_at(k - 1)`: cần tìm node đứng trước vị trí chèn, tối đa k - 1 bước. Bản cài đặt còn gọi `count()` để kiểm tra giới hạn, nên tổng thời gian vẫn là O(n).
- `remove_at(k - 1)`: cần tìm node đứng trước node cần xóa, tối đa k - 1 bước. Bản cài đặt gọi `count()` để kiểm tra giới hạn, nên tổng thời gian là O(n).
- `page(k)`: gọi `count()` và duyệt đến vị trí bắt đầu; số node phải đi qua phụ thuộc vị trí bắt đầu.

## 6. Độ phức tạp Big-O

| Hàm | Độ phức tạp | Giải thích |
|---|---|---|
| `get` | O(n) | Duyệt từ head đến chỉ số cần tìm |
| `insert_at` | O(n) | Đếm node và tìm vị trí chèn |
| `remove_at` | O(n) | Đếm node và tìm node cần xóa |
| `page` | O(n) | Đếm node và duyệt đến vị trí bắt đầu |
| `count` | O(n) | Duyệt toàn bộ danh sách |
| `add_last` | O(1) | Có tail nên nối node mới trực tiếp |

### So sánh chèn đầu: danh sách liên kết đơn và list Python

**Danh sách liên kết đơn:**
- Tạo node mới.
- Cho `new_node.next` trỏ đến `head`.
- Cập nhật `head`.
- Không phải dịch chuyển các node khác.
- Thời gian O(1).

**List Python:**
- Khi chèn bằng `list.insert(0, value)`, các phần tử hiện có phải dịch chuyển sang phải.
- Với n phần tử, có thể phải dịch chuyển n phần tử.
- Thời gian O(n).

Vì vậy, danh sách liên kết đơn có lợi thế khi thường xuyên chèn hoặc xóa ở đầu danh sách.

## 7. Kết luận

Chương trình sử dụng danh sách liên kết đơn có `head` và `tail` để quản lý khách đặt cọc. Các thao tác thêm cuối, chèn ưu tiên, hủy theo vị trí và xem trang được cài đặt bằng cách thay đổi liên kết giữa các node.

Các trường hợp đặc biệt như danh sách rỗng, chèn đầu, chèn cuối, hủy cuối, mã trùng và vị trí không hợp lệ đều được xử lý.
