
# PHÂN TÍCH VÀ THIẾT KẾ: KẾ HOẠCH TIẾT KIỆM GÓP TĂNG DẦN

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `savings_schedule` | `balance`, `goal`, `monthly`, `step`: int hoặc float | List các tuple `(tháng, số dư cuối tháng)` | `[]` nếu đã đủ mục tiêu; `None` nếu dữ liệu sai hoặc không đạt sau 600 tháng |
| `months_needed` | 4 tham số giống `savings_schedule` | Số nguyên là số tháng cần thiết | `0` nếu đã đủ; `None` nếu dữ liệu sai hoặc không khả thi |
| `plan_message` | 4 tham số giống `savings_schedule` | Chuỗi thông báo kết quả | Một trong ba thông báo: đã đủ, không đạt trong 600 tháng, dữ liệu không hợp lệ |

**Giải thích:**

- `balance`: số dư hiện tại, không được âm.
- `goal`: số tiền mục tiêu, phải lớn hơn 0.
- `monthly`: mức góp tháng đầu.
- `step`: mức tăng mỗi tháng, có thể bằng 0 hoặc âm.
- Mức góp tháng thứ k được tính bằng: `monthly + (k - 1) * step`.
- Nếu mức góp nhỏ hơn hoặc bằng 0 thì không cộng vào số dư.

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

Cả ba hàm đều sử dụng vòng lặp hoặc gọi hàm phụ, không sử dụng đệ quy.

| Hàm | Cơ sở | Phần ghép | Tiến về cơ sở | Độ sâu lớn nhất |
|---|---|---|---|---|
| `savings_schedule` | Đã đủ mục tiêu hoặc đã kiểm tra 600 tháng | Tính mức góp, cập nhật số dư và thêm vào lịch | Biến `month` tăng dần từ 1 đến 600 | 1 |
| `months_needed` | Lịch rỗng hoặc lịch không khả thi | Lấy số tháng từ lịch | Không có đệ quy, sử dụng kết quả hàm phụ | 2 |
| `plan_message` | Đã đủ, dữ liệu sai hoặc không khả thi | Tạo thông báo từ lịch tiết kiệm | Không có đệ quy, sử dụng kết quả hàm phụ | 2 |

### Ba câu hỏi kiểm tra theo Lesson 01

**Câu 1: Trường hợp cơ sở là gì?**

- Đã đủ mục tiêu.
- Dữ liệu không hợp lệ.
- Đã kiểm tra hết 600 tháng nhưng chưa đạt mục tiêu.

**Câu 2: Mỗi bước có tiến gần đến trường hợp cơ sở không?**

Có. Biến `month` tăng thêm 1 sau mỗi vòng lặp, tối đa 600 tháng nên chương trình luôn kết thúc.

**Câu 3: Hàm có trả về kết quả đúng ở trường hợp cơ sở không?**

Có. Trả về `[]`, lịch tiết kiệm hoặc `None` tùy trường hợp.

### Vì sao không dùng đệ quy?

- Số tháng tối đa có thể lên tới 600.
- Đệ quy tạo nhiều lời gọi hàm và sử dụng bộ nhớ cho call stack.
- Nếu tăng giới hạn kế hoạch trong tương lai, nguy cơ `RecursionError` sẽ tăng.
- Vòng lặp dễ kiểm soát, tiết kiệm bộ nhớ và phù hợp với bài toán tính toán tuần tự.

Lưu ý: Độ sâu 2 ở hai hàm sau là do một hàm gọi `savings_schedule`, không phải đệ quy.

## 3. Đệ quy hay vòng lặp cho savings_schedule; giới hạn 600 tháng

Chọn vòng lặp thay vì đệ quy.

Nếu triển khai bằng đệ quy theo tháng:

- Trường hợp cơ sở 1: `balance >= goal`, trả về lịch rỗng.
- Trường hợp cơ sở 2: dữ liệu không hợp lệ, trả về `None`.
- Trường hợp cơ sở 3: đã kiểm tra đủ 600 tháng nhưng chưa đạt mục tiêu, trả về `None`.
- Tham số tiến về cơ sở: số tháng đã thực hiện tăng thêm 1 sau mỗi lần gọi.
- Độ sâu call stack tối đa: 601 lời gọi nếu tính cả lời gọi ban đầu và lời gọi kiểm tra kết thúc.

Giới hạn 600 tháng giúp chương trình không chạy vô hạn, nhưng đệ quy vẫn không phải lựa chọn tốt vì số lời gọi có thể vượt giới hạn đệ quy an toàn của Python trong một số môi trường.

Vòng lặp giải quyết được vấn đề này mà không cần thay đổi giới hạn đệ quy của Python.

## 4. Chạy tay bẫy 2

Đầu vào:

- Số dư: `0đ`
- Mục tiêu: `3.000.000đ`
- Mức góp tháng đầu: `-200.000đ`
- Mức tăng mỗi tháng: `100.000đ`

| Tháng | Mức góp | Có góp? | Số dư |
|---|---:|---|---:|
| 1 | -200.000đ | Không | 0đ |
| 2 | -100.000đ | Không | 0đ |
| 3 | 0đ | Không | 0đ |
| 4 | 100.000đ | Có | 100.000đ |

Giải thích: Mức góp nhỏ hơn hoặc bằng 0 thì không cộng vào số dư. Tuy nhiên, tháng đó vẫn được tính vào kế hoạch.

## 5. Độ phức tạp

Gọi `m` là số tháng cần thiết để đạt mục tiêu, với `m <= 600`.

| Hàm | Thời gian | Bộ nhớ |
|---|---|---|
| `savings_schedule` | O(m) | O(m) |
| `months_needed` | O(m) | O(m) |
| `plan_message` | O(m) | O(m) |

**Giải thích:**

- `savings_schedule`: mỗi tháng thực hiện một lần tính toán và thêm một tuple vào danh sách. Danh sách chứa tối đa 600 phần tử.
- `months_needed`: gọi `savings_schedule`, sau đó lấy độ dài danh sách.
- `plan_message`: gọi `savings_schedule`, sau đó lấy thông tin tháng cuối và tạo chuỗi thông báo.
- Bộ nhớ O(m) chủ yếu dành cho danh sách lịch tiết kiệm.
- Call stack của các hàm có độ sâu tối đa 2 trong chuỗi gọi hàm.

Nếu kế hoạch không đạt mục tiêu, số vòng lặp vẫn bị giới hạn ở 600 nên thời gian thực hiện là O(600), tương đương O(1) khi coi giới hạn 600 là hằng số cố định.

---

# NGHIÊN CỨU MỞ RỘNG

## 1. Giới hạn độ sâu đệ quy và rủi ro khi nâng giới hạn

Python cung cấp hai hàm:

- `sys.getrecursionlimit()`: lấy giới hạn độ sâu đệ quy hiện tại.
- `sys.setrecursionlimit(limit)`: thiết lập giới hạn độ sâu đệ quy mới.

Giới hạn đệ quy có tác dụng ngăn chương trình gọi hàm lồng nhau quá sâu, khiến ngăn xếp C (C stack) bị tràn và làm Python bị lỗi hoặc sập chương trình.

Nếu nâng giới hạn quá cao:

- Chương trình có thể sử dụng quá nhiều tài nguyên ngăn xếp.
- Có nguy cơ tràn C stack.
- Python có thể bị sập đột ngột thay vì kịp đưa ra `RecursionError`.
- Giới hạn an toàn phụ thuộc vào nền tảng và môi trường chạy Python.

Vì vậy, không nên tùy tiện đặt giới hạn đệ quy lên một con số rất lớn.

## 2. Thực nghiệm bằng file nghien_cuu.py

Tạo file `nghien_cuu.py` để kiểm tra độ sâu đệ quy lớn nhất với giới hạn mặc định và giới hạn 5.000.

Chạy chương trình:

```bash
python nghien_cuu.py
```

Chương trình sẽ in ra:
- Phiên bản Python đang sử dụng.
- Giới hạn đệ quy mặc định.
- Độ sâu đệ quy chạy được với giới hạn mặc định.
- Độ sâu đệ quy chạy được với giới hạn 5.000.

Lưu ý: Kết quả thực nghiệm phụ thuộc vào phiên bản Python, hệ điều hành và độ sâu ngăn xếp tại thời điểm gọi hàm. Không nên tự điền một con số cố định khi chưa chạy thử trên máy của mình.

## 3. Bảng kết quả thực nghiệm

| Giới hạn | Độ sâu chạy được |
|---|---:|
| Mặc định | Điền kết quả chạy `nghien_cuu.py` |
| 5.000 | Điền kết quả chạy `nghien_cuu.py` |

**Phiên bản Python:** Điền theo dòng `Python version` mà chương trình in ra.

## 4. Đề xuất khi nâng lên 5.000 tháng

Nếu nhóm nâng giới hạn kế hoạch từ 600 lên 5.000 tháng, em đề xuất tiếp tục sử dụng vòng lặp cho `savings_schedule()`.

Lý do:

1. Vòng lặp không làm tăng độ sâu call stack theo số tháng.
2. Không phụ thuộc vào `sys.setrecursionlimit()`.
3. Tránh nguy cơ `RecursionError` và tràn ngăn xếp.
4. Chỉ cần thay đổi giới hạn từ 600 thành 5.000.
5. Có thể tiếp tục sử dụng cách tính lịch hiện tại mà không cần thay đổi thuật toán.

Nếu muốn viết bằng đệ quy để phục vụ mục đích học tập, cần bổ sung trường hợp cơ sở khi đạt 5.000 tháng. Tuy nhiên, không nên chọn cách này cho ứng dụng thực tế.

## 5. Nguồn đã đọc

1. Python Software Foundation – Tài liệu chính thức về module sys, hai hàm `getrecursionlimit()` và `setrecursionlimit()`:
   https://docs.python.org/3/library/sys.html#sys.getrecursionlimit

2. Python Software Foundation – Tài liệu về xử lý ngoại lệ trong Python C API:
   https://docs.python.org/3/c-api/exceptions.html
