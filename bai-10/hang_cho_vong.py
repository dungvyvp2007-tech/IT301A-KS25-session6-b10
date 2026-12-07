import time


class KitchenQueue:
    """Hàng chờ vòng (Circular Queue) dung lượng cố định cho màn hình bếp GrabFood."""

    def __init__(self, capacity: int):
        # Kiểm tra chặt chẽ kiểu số nguyên dương (loại trừ bool vì isinstance(True, int) là True trong Python)
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Sức chứa phải là số nguyên dương")

        self._capacity = capacity
        # Vùng lưu trữ cố định, tuyệt đối không thay đổi kích thước về sau
        self._data = [None] * capacity
        # Con trỏ đầu hàng, con trỏ vị trí ghi tiếp theo và số lượng phần tử hiện tại
        self._head = 0
        self._tail = 0
        self._size = 0

    def enqueue(self, code) -> bool:
        """Thêm đơn mới vào cuối hàng trong thời gian O(1)."""
        if self.is_full():
            return False

        self._data[self._tail] = code
        # Phép chia lấy dư giúp con trỏ tự động quay về 0 khi chạm cuối mảng (O(1))
        self._tail = (self._tail + 1) % self._capacity
        self._size += 1
        return True

    def dequeue(self):
        """Lấy và xóa đơn đứng đầu hàng trong thời gian O(1)."""
        if self._size == 0:
            return None

        order_code = self._data[self._head]
        # Xóa tham chiếu về None để Garbage Collector thu hồi bộ nhớ (Bẫy 4)
        self._data[self._head] = None
        # Dịch chuyển con trỏ đầu hàng theo vòng tròn (O(1), không dồn phần tử)
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        return order_code

    def peek(self):
        """Xem mã đơn đứng đầu hàng mà không xóa trong thời gian O(1)."""
        if self._size == 0:
            return None
        return self._data[self._head]

    def size(self) -> int:
        """Trả về số lượng đơn đang chờ trong thời gian O(1)."""
        return self._size

    def is_full(self) -> bool:
        """Kiểm tra hàng chờ đã đầy chưa trong thời gian O(1)."""
        return self._size == self._capacity

    def to_list(self) -> list:
        """Trả về danh sách các đơn từ đầu tới cuối hàng theo đúng thứ tự."""
        result = []
        for i in range(self._size):
            index = (self._head + i) % self._capacity
            result.append(self._data[index])
        return result


# =====================================================================
# Kịch bản chạy thử mặc định (Giữ nguyên theo đề bài)
# =====================================================================
if __name__ == "__main__":
    q = KitchenQueue(3)
    added = [q.enqueue("GF1"), q.enqueue("GF2"), q.enqueue("GF3"), q.enqueue("GF4")]
    print("Thêm 4 đơn:", added)

    cooked = q.dequeue()
    print(f"Nấu: {cooked} | đầu hàng: {q.peek()} | hàng: {q.to_list()}")

    added_gf5 = q.enqueue("GF5")
    print(f"Thêm GF5: {added_gf5} | hàng: {q.to_list()} | đầy: {q.is_full()}")

    cooked_all = [q.dequeue(), q.dequeue(), q.dequeue(), q.dequeue()]
    print(f"Nấu hết: {cooked_all} | còn: {q.size()}")

    # Kiểm thử hiệu năng 200.000 đơn
    big_q = KitchenQueue(50)
    cooked_count = 0
    for i in range(200_000):
        if big_q.is_full():
            big_q.dequeue()
            cooked_count += 1
        big_q.enqueue(f"GF{i}")

    print(
        f"200.000 đơn, đã nấu: {cooked_count} | "
        f"đang chờ: {big_q.size()} | đầu hàng: {big_q.peek()}"
    )