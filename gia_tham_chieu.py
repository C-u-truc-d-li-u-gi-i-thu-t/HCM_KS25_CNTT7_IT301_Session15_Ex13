"""Tìm giá thấp thứ k trong danh mục mà không thay đổi danh sách đầu vào."""


def kth_cheapest_v1(prices, k):
    """Selection sort trên bản sao; O(n^2) thời gian, O(n) bộ nhớ phụ."""
    work = list(prices)
    n = len(work)
    for i in range(k):
        smallest = i
        for j in range(i + 1, n):
            if work[j] < work[smallest]:
                smallest = j
        work[i], work[smallest] = work[smallest], work[i]
    return work[k - 1]


def kth_cheapest_v2(prices, k):
    """Giữ k giá nhỏ nhất đã sắp xếp; O(n*k) thời gian, O(k) bộ nhớ phụ."""
    smallest = []
    for price in prices:
        position = 0
        while position < len(smallest) and smallest[position] <= price:
            position += 1
        if position < k:
            smallest.insert(position, price)
            if len(smallest) > k:
                smallest.pop()
    return smallest[k - 1]


def reference_line(prices, k):
    """Dòng hiển thị giá; kiểm tra danh mục rỗng trước khoảng hợp lệ của k."""
    if not prices:
        return "Không có sản phẩm"
    if not isinstance(k, int) or not 1 <= k <= len(prices):
        return f"k phải từ 1 đến {len(prices)}"
    price = kth_cheapest_v2(prices, k)
    return f"Giá thấp thứ {k}: {price} nghìn"


if __name__ == "__main__":
    import sys

    # Dùng UTF-8 để các thông báo tiếng Việt in đúng trên Windows PowerShell.
    sys.stdout.reconfigure(encoding="utf-8")
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)
