# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trường hợp đặc biệt |
|---|---|---|---|
| `kth_cheapest_v1(prices, k)` | `prices`: list giá số; `k`: số nguyên từ 1 đến n | Giá nhỏ thứ k, tính cả giá trùng | Hàm lõi giả định k hợp lệ; không sửa list gốc |
| `kth_cheapest_v2(prices, k)` | Như v1 | Cùng kết quả v1 | Hàm lõi giả định k hợp lệ; không sửa list gốc |
| `reference_line(prices, k)` | Như trên | Chuỗi `Giá thấp thứ k: x nghìn` | List rỗng: `Không có sản phẩm`; k sai: `k phải từ 1 đến n` |

## 2. Giải pháp 1: selection sort một phần

Chỉ cần tìm k vị trí nhỏ nhất nên selection sort dừng sau k lượt, không cần sắp xếp phần còn lại. Mỗi lượt chọn phần tử nhỏ nhất chưa xử lý rồi đưa nó về đầu đoạn chưa sắp xếp. Với ví dụ, sau lượt 1 list làm việc là `[75, 99, 149, 389, 129, 99, 459, 259, 199]`; sau lượt 2 là `[75, 99, 149, 389, 129, 99, 459, 259, 199]`; lượt 3 chọn 99 ở vị trí sau và đưa về vị trí thứ ba, kết quả là 99.

Thuật toán:

1. Sao chép `prices` thành `work`.
2. Với mỗi vị trí `i` từ 0 đến k-1, quét đoạn `i+1..n-1` để tìm chỉ số nhỏ nhất.
3. Đổi phần tử nhỏ nhất vào vị trí i.
4. Trả về `work[k-1]`.

## 3. Giải pháp 2: duy trì k giá nhỏ nhất

Giữ một list `smallest` có tối đa k phần tử và luôn được sắp tăng dần. Với mỗi giá đầu vào, tìm vị trí chèn; nếu giá nằm trong k giá nhỏ nhất thì chèn vào, và bỏ phần tử cuối nếu list dài hơn k. Ví dụ với k=3: sau 259 là `[259]`; sau 99 là `[99, 259]`; sau 149 là `[99, 149, 259]`; sau 389 không đổi; sau 129 là `[99, 129, 149]`; sau 99 là `[99, 99, 129]`; sau 459 không đổi; sau 75 là `[75, 99, 99]`. Kết quả là phần tử thứ ba, 99.

Thuật toán:

1. Khởi tạo `smallest` rỗng.
2. Với từng giá, dò từ trái qua phải đến vị trí đầu tiên có giá lớn hơn giá hiện tại hoặc hết list.
3. Nếu vị trí tìm được nhỏ hơn k, chèn giá tại đó; nếu độ dài vượt k, bỏ phần tử cuối.
4. Trả về `smallest[k-1]`.

## 4. Số phép so sánh và số đo

Với v1, số so sánh chính xác là tổng `n-1 + n-2 + ... + n-k`, tức `kn - k(k+1)/2`. V2 có tối đa k phép so sánh cho mỗi giá, nên tối đa `nk`; số thực tế phụ thuộc thứ tự và giá trị dữ liệu. Bảng dùng dữ liệu số nguyên ngẫu nhiên với `random.Random(301)`, k=3; đếm phép so sánh trong vòng dò của v2. Thời gian là trung bình 30 lần gọi, đo bằng `timeit`.

| n | V1 so sánh | V2 so sánh | V1 trung bình (ms/lần) | V2 trung bình (ms/lần) |
|---:|---:|---:|---:|---:|
| 1.000 | 2.994 | 2.972 | 0,098 | 0,178 |
| 2.000 | 5.994 | 5.972 | 0,195 | 0,375 |
| 4.000 | 11.994 | 11.968 | 0,383 | 0,708 |

Môi trường đo: Python 3.12.4, Windows, AMD Ryzen 7 7435HS.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1: selection sort một phần | Giải pháp 2: danh sách k giá nhỏ nhất |
|---|---|---|
| Thời gian | O(nk), tệ nhất O(n²) khi k gần n | O(nk), tệ nhất O(n²) khi k gần n |
| Bộ nhớ phụ | O(n), do sao chép toàn bộ danh sách | O(k), chỉ lưu k giá nhỏ nhất |
| Kết quả đo | Nhanh hơn trong phép đo này | Chậm hơn một chút do dò và chèn vào list |
| Dễ đọc, dễ bảo trì | Cách chọn phần tử nhỏ nhất quen thuộc, dễ theo dõi | Cần hiểu invariant rằng list nhỏ luôn tăng dần và dài tối đa k |
| Phù hợp bối cảnh | Dễ trình bày, nhưng tốn bộ nhớ theo n | Tốt khi k nhỏ và danh mục lớn; ít bộ nhớ |

## 6. Lựa chọn và lý do

`reference_line` dùng giải pháp 2. Với k=3 và n=5.000, mỗi lần gọi chỉ giữ tối đa ba giá, đáp ứng tốt tình huống tra cứu nhiều lần và dùng O(k) bộ nhớ phụ. Phép đo cho thấy v2 chậm hơn một chút ở dữ liệu 1.000–4.000 phần tử, nhưng vẫn rất nhỏ so với giới hạn 2 giây cho 100 lần gọi. Khi k gần n, cách này có thể tốn O(n²); nếu cần nhiều giá trị k trên cùng danh mục, nên sắp xếp một bản sao một lần rồi truy vấn nhiều lần.

## 7. Chạy tay (k = 3)

Danh sách ban đầu: `[259, 99, 149, 389, 129, 99, 459, 75, 199]`.

**V1 — selection sort một phần** (số so sánh trong lượt):

| Lượt | Đoạn đang xét | Giá nhỏ nhất | List làm việc sau lượt |
|---:|---|---:|---|
| 1 | `[259, 99, 149, 389, 129, 99, 459, 75, 199]` | 75 | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| 2 | `[99, 149, 389, 129, 99, 459, 259, 199]` | 99 | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| 3 | `[149, 389, 129, 99, 459, 259, 199]` | 99 | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` |

Số so sánh: 8 + 7 + 6 = 21. Giá thứ ba là 99.

**V2 — duy trì k giá nhỏ nhất** (list làm việc sau mỗi giá):

| Giá vừa xét | List làm việc |
|---:|---|
| 259 | `[259]` |
| 99 | `[99, 259]` |
| 149 | `[99, 149, 259]` |
| 389 | `[99, 149, 259]` |
| 129 | `[99, 129, 149]` |
| 99 | `[99, 99, 129]` |
| 459 | `[99, 99, 129]` |
| 75 | `[75, 99, 99]` |
| 199 | `[75, 99, 99]` |

Số so sánh: 0 + 1 + 2 + 3 + 2 + 2 + 3 + 1 + 3 = 17. Giá thứ ba là 99.
