================================================================================
PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP: HÀNG CHỜ VÒNG (CIRCULAR QUEUE) - GRABFOOD
================================================================================

1. PHÂN TÍCH INPUT / OUTPUT VÀ XỬ LÝ EDGE CASES (BẪY DỮ LIỆU)
--------------------------------------------------------------------------------
- KitchenQueue(capacity):
  + Input: capacity (int - sức chứa tối đa của hàng chờ).
  + Output: Khởi tạo đối tượng hàng chờ. Nếu capacity không phải kiểu int, là bool, hoặc <= 0, ném ngoại lệ ValueError("Sức chứa phải là số nguyên dương").

- enqueue(code):
  + Input: code (str hoặc bất kỳ kiểu dữ liệu nào đại diện cho mã đơn hàng).
  + Output (Bình thường): True nếu thêm thành công vào cuối hàng.
  + Output (Bẫy 1 - Đầy): Trả về False, không ghi đè dữ liệu cũ, giữ nguyên trạng thái.
  + Output (Bẫy 2 - Quay vòng): Trả về True, ghi đè vào ô trống ở đầu mảng (chỉ số 0, 1...) khi con trỏ cuối vượt quá capacity - 1.
  + Output (Bẫy 3 - Hàng 1 chỗ): Trả về True khi hàng rỗng, trả về False nếu đã có 1 đơn.

- dequeue():
  + Input: Không có.
  + Output (Bình thường): Trả về mã đơn (code) đứng đầu hàng và giải phóng ô đó.
  + Output (Bẫy 1 - Rỗng): Trả về None.
  + Output (Bẫy 4 - Không giữ tham chiếu thừa): Gán _data[head] = None trước khi dịch chuyển con trỏ đầu để tránh rò rỉ bộ nhớ (memory leak).

- peek():
  + Input: Không có.
  + Output: Trả về mã đơn ở vị trí đầu hàng (_data[head]) mà không xóa. Nếu hàng rỗng (size == 0), trả về None.

- size():
  + Input: Không có.
  + Output: Số nguyên (int) biểu thị số lượng đơn hiện đang nằm trong hàng chờ (0 <= size <= capacity).

- is_full():
  + Input: Không có.
  + Output: Boolean (True nếu size == capacity, ngược lại False).

- to_list():
  + Input: Không có.
  + Output: Danh sách (list) chứa các mã đơn theo đúng thứ tự từ đầu hàng đến cuối hàng. Nếu rỗng trả về [].


2. THIẾT KẾ GIẢI PHÁP & MINH HỌA VÙNG LƯU TRỮ (BẪY 2)
--------------------------------------------------------------------------------
Để đạt độ phức tạp O(1) mà không dịch chuyển phần tử, ta sử dụng kỹ thuật Mảng vòng (Circular Buffer / Ring Buffer) với 3 biến trạng thái bổ sung trong __init__:
- _head (int): Chỉ số (index) của phần tử đứng đầu hàng chờ (mặc định = 0).
- _tail (int): Chỉ số (index) của ô trống tiếp theo sẽ ghi đơn mới vào (mặc định = 0).
- _size (int): Số lượng đơn hiện có trong hàng chờ (mặc định = 0). Dùng biến này giúp phân biệt rành mạch trạng thái Rỗng (_size == 0) và Đầy (_size == capacity) khi _head == _tail.

Minh họa vùng lưu trữ 3 ô (capacity = 3) qua từng bước của Bẫy 2:

Bước 0: Khởi tạo KitchenQueue(3)
Mảng _data: [ None , None , None ]
Chỉ số:       0      1      2
Trạng thái: _head = 0, _tail = 0, _size = 0

Bước 1: Thêm 3 đơn ("GF1", "GF2", "GF3") -> Hàng đầy
Mảng _data: [ "GF1" , "GF2" , "GF3" ]
Chỉ số:        0       1       2
Trạng thái: _head = 0, _tail = 0 (quay vòng từ 2 về 0), _size = 3

Bước 2: Lấy 2 đơn (dequeue() 2 lần -> lấy "GF1", "GF2")
Mảng _data: [ None , None , "GF3" ]
Chỉ số:        0      1       2
Trạng thái: _head = 2, _tail = 0, _size = 1

Bước 3: Thêm 2 đơn mới ("GF4", "GF5") -> Tận dụng ô trống ở đầu mảng
- Thêm "GF4" vào _tail = 0 -> _tail tăng lên 1.
- Thêm "GF5" vào _tail = 1 -> _tail tăng lên 2.
Mảng _data: [ "GF4" , "GF5" , "GF3" ]
Chỉ số:        0       1       2
Trạng thái: _head = 2, _tail = 2, _size = 3
Thứ tự duyệt từ _head (2) đi _size (3) bước: "GF3" -> "GF4" -> "GF5" (Đúng thứ tự).


3. CÔNG THỨC QUAY VÒNG (MODULO ARITHMETIC)
--------------------------------------------------------------------------------
- Công thức tính ô ghi đơn mới sau khi enqueue thành công:
  _tail = (_tail + 1) % _capacity

- Công thức tính ô đầu hàng mới sau khi dequeue thành công:
  _head = (_head + 1) % _capacity

- Cơ chế "quay về đầu vùng":
  Phép chia lấy dư (%) với _capacity luôn trả về giá trị trong khoảng [0, _capacity - 1]. Khi con trỏ đang ở ô cuối cùng (_capacity - 1), cộng thêm 1 sẽ bằng _capacity. Lúc này (_capacity % _capacity) = 0, con trỏ tự động quay lại chỉ số 0 của mảng mà không cần câu lệnh rẽ nhánh if/else.


4. SO SÁNH HIỆU NĂNG VỚI BẢN CŨ (LIST + POP(0))
--------------------------------------------------------------------------------
Giả sử hàng chờ luôn duy trì trạng thái đầy 50 đơn (capacity = 50) trong suốt quá trình xử lý 200.000 đơn:
- Bản cũ dùng list.pop(0): Mỗi lần lấy 1 đơn ở vị trí 0, Python phải dịch chuyển 49 tham chiếu phía sau lên 1 bậc.
  Tổng số lần dịch tham chiếu = 200.000 * (50 - 1) = 9.800.000 lượt dịch chuyển.
  (Nếu tính cả giai đoạn làm rỗng 49 đơn cuối cùng: 199.950 * 49 + (49 * 50) / 2 = 9.798.775 lượt).
- Bản mới dùng Circular Queue:
  Tổng số lượt dịch tham chiếu = 0 (Chỉ cập nhật giá trị số nguyên của con trỏ _head và _tail).


5. CHIẾN LƯỢC MỞ RỘNG MẢNG ĐỘNG (DYNAMIC RESIZING)
--------------------------------------------------------------------------------
Nếu bếp được cấp thêm bộ nhớ (ví dụ nhân đôi sức chứa lên new_capacity = _capacity * 2) khi hàng đầy và _head > 0:
- Không được sao chép nguyên trạng mảng cũ sang mảng mới vì sẽ làm đứt gãy thứ tự vòng (các phần tử ở đầu mảng cũ sẽ nằm trước phần tử ở _head).
- Cách làm chuẩn: Cấp phát mảng mới new_data = [None] * new_capacity. Duyệt i từ 0 đến _size - 1, chép phần tử tại vị trí (_head + i) % _capacity của mảng cũ vào vị trí i của mảng mới:
  new_data[i] = _data[(_head + i) % _capacity]
- Sau khi chép xong, cập nhật lại:
  _data = new_data
  _head = 0
  _tail = _size
  _capacity = new_capacity


6. BẢNG DỮ LIỆU THỬ NGHIỆM (TEST CASES)
--------------------------------------------------------------------------------
STT | Kịch bản / Bẫy phủ        | Thao tác thực hiện                       | Kết quả mong đợi (Tính tay)       | Kết quả chạy thật
----+---------------------------+------------------------------------------+-----------------------------------+-------------------
 1  | Khởi tạo sai (Ràng buộc)  | KitchenQueue(0), KitchenQueue(-5)        | Ném ValueError                    | Ném ValueError
 2  | Bẫy 1: Đầy và Rỗng        | Q(2): deq(), enq(A), enq(B), enq(C)      | None, True, True, False           | None, True, True, False
 3  | Bẫy 2: Quay vòng đầu mảng| Q(3): enq(1,2,3), deq()*2, enq(4,5)      | to_list() == ['3', '4', '5']      | ['3', '4', '5']
 4  | Bẫy 3: Hàng 1 chỗ         | Q(1): enq(A), enq(B), deq(), enq(C)      | True, False, 'A', True            | True, False, 'A', True
 5  | Bẫy 4: Tham chiếu thừa    | Q(3): enq(A,B), deq()*2 -> kiểm tra _data| _data == [None, None, None]       | [None, None, None]
 6  | Bẫy 5: Hiệu năng 200k đơn | Q(50): 200.000 lượt enq + 199.960 deq    | Chạy < 1s, size() == 40           | ~0.08s, size() == 40


7. ĐỘ PHỨC TẠP THUẬT TOÁN (BIG-O)
--------------------------------------------------------------------------------
- enqueue(code) : O(1) - Chỉ gán giá trị vào mảng theo index và tính modulo.
- dequeue()     : O(1) - Chỉ đọc/xóa giá trị theo index và tính modulo.
- peek()        : O(1) - Truy xuất trực tiếp phần tử tại _data[_head].
- size()        : O(1) - Trả về biến _size được duy trì sẵn.
- is_full()     : O(1) - So sánh _size == _capacity.
- to_list()     : O(k) với k là số đơn hiện có (k <= capacity), trường hợp xấu nhất O(capacity).
- Bộ nhớ phụ    : O(capacity) cho mảng cố định _data; bộ nhớ biến điều khiển là O(1).
================================================================================