"""Nghiep vu danh sach dat coc truoc dien thoai moi cua CellphoneS.

Danh sach lien ket don co head va tail.
Vi tri nguoi dung nhap dem tu 1, chi so noi bo dem tu 0.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sach lien ket don co head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Chuoi dang A -> B -> None."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Dem so node bang cach duyet danh sach."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Them value vao cuoi danh sach."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Lay gia tri tai chi so index, bat dau tu 0."""
        if not isinstance(index, int) or isinstance(index, bool) or index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        current = self.head
        current_index = 0
        while current is not None:
            if current_index == index:
                return current.value
            current = current.next
            current_index += 1

        raise IndexError("Chỉ số ngoài phạm vi")

    def insert_at(self, index, value):
        """Chen node tai chi so index."""
        if not isinstance(index, int) or isinstance(index, bool):
            raise IndexError("Chỉ số ngoài phạm vi")

        total = self.count()
        if index < 0 or index > total:
            raise IndexError("Chỉ số ngoài phạm vi")

        new_node = Node(value)

        # Chen vao dau danh sach.
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            return

        # Tim node dung ngay truoc vi tri can chen.
        previous = self.head
        for _ in range(index - 1):
            previous = previous.next

        new_node.next = previous.next
        previous.next = new_node

        # Neu chen vao cuoi, cap nhat tail.
        if new_node.next is None:
            self.tail = new_node

    def remove_at(self, index):
        """Xoa node tai chi so index va tra ve gia tri."""
        if not isinstance(index, int) or isinstance(index, bool):
            raise IndexError("Chỉ số ngoài phạm vi")

        total = self.count()
        if index < 0 or index >= total:
            raise IndexError("Chỉ số ngoài phạm vi")

        # Xoa node dau tien.
        if index == 0:
            removed = self.head
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return removed.value

        # Tim node dung truoc node can xoa.
        previous = self.head
        for _ in range(index - 1):
            previous = previous.next

        removed = previous.next
        previous.next = removed.next

        # Neu xoa node cuoi, cap nhat tail.
        if removed is self.tail:
            self.tail = previous

        return removed.value


def make_list():
    """Danh sach mau KH101 den KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Chuan hoa va kiem tra ma khach; ma phai co dang KH va 3 chu so."""
    code = str(text).strip().upper()

    if len(code) != 5 or code[:2] != "KH" or not code[2:].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        current = current.next

    return code


def parse_position(text, largest):
    """Chuyen vi tri nhap vao thanh so nguyen hop le."""
    try:
        position = int(str(text).strip())
    except (ValueError, TypeError):
        raise ValueError("Vị trí phải là số nguyên")

    if position < 1 or position > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")

    return position


def deposit(customers, text):
    """Nhan dat coc va them khach vao cuoi danh sach."""
    code = check_code(customers, text)
    customers.add_last(code)
    return code, customers.count()


def prioritize(customers, text, position_text):
    """Chen khach uu tien vao vi tri duoc yeu cau."""
    # Kiem tra ma truoc vi tri theo yeu cau de bai.
    code = check_code(customers, text)
    total = customers.count()
    position = parse_position(position_text, total + 1)
    customers.insert_at(position - 1, code)
    return code, position


def cancel_at(customers, position_text):
    """Huy suat dat coc theo vi tri."""
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")

    position = parse_position(position_text, total)
    code = customers.remove_at(position - 1)
    return code, position


def page(customers, start_text):
    """Lay toi da 3 khach bat dau tu vi tri duoc yeu cau."""
    total = customers.count()
    start = parse_position(start_text, total)

    result = []
    index = start - 1
    end = min(index + PAGE_SIZE, total)

    while index < end:
        result.append((index + 1, customers.get(index)))
        index += 1

    return result
