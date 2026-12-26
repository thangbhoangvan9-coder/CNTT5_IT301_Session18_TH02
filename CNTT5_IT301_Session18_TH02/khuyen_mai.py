"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""

MIN_PRICE = 1000
MAX_PRICE = 5000000


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def _normalize_name(name):
    return name.strip().lower()


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    if isinstance(text, bool):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")

    if isinstance(text, int):
        value = text
    elif isinstance(text, str):
        s = text.strip()
        if not s:
            raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
        # Từ chối số thập phân, ký hiệu khoa học, dấu phẩy/chấm phân cách, chữ
        if s.startswith(("+", "-")):
            sign, digits = s[0], s[1:]
            if not digits.isdigit():
                raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
            value = int(sign + digits)
        else:
            if not s.isdigit():
                raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
            value = int(s)
    else:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")

    if value < MIN_PRICE or value > MAX_PRICE:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    return value


def find_index(items, name):
    """Vị trí sản phẩm có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target = _normalize_name(name)
    for i, (item_name, _) in enumerate(items):
        if _normalize_name(item_name) == target:
            return i
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")

    price = check_price(price_text)

    if find_index(items, clean_name) != -1:
        raise ValueError(f"Sản phẩm đã có: {clean_name}")

    items.append((clean_name, price))
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")

    new_price = check_price(price_text)

    idx = find_index(items, clean_name)
    if idx == -1:
        raise ValueError(f"Không có sản phẩm {clean_name}")

    old_name, old_price = items[idx]
    items[idx] = (old_name, new_price)
    return (old_name, old_price, new_price)


def comes_first(x, y):
    """True nếu x đứng trước hoặc ngang y: giá nhỏ hơn, cùng giá thì tên nhỏ hơn hoặc bằng."""
    name_x, price_x = x
    name_y, price_y = y
    if price_x != price_y:
        return price_x < price_y
    return _normalize_name(name_x) <= _normalize_name(name_y)


def _merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort_items(items):
    """List MỚI xếp giá tăng dần, cùng giá theo tên; Merge sort tự viết (cắt tại len // 2); không sửa items."""
    n = len(items)
    if n == 0:
        return []
    if n == 1:
        return [items[0]]

    mid = n // 2
    left_sorted = merge_sort_items(items[:mid])
    right_sorted = merge_sort_items(items[mid:])
    return _merge(left_sorted, right_sorted)


def cheapest(items, k_text):
    """k sản phẩm rẻ nhất (k từ 1 đến số sản phẩm), theo thứ tự tăng dần."""
    n = len(items)
    if isinstance(k_text, bool):
        raise ValueError(f"Số sản phẩm phải từ 1 đến {n}")

    if isinstance(k_text, int):
        k = k_text
    elif isinstance(k_text, str):
        s = k_text.strip()
        if not s:
            raise ValueError(f"Số sản phẩm phải từ 1 đến {n}")
        if s.startswith(("+", "-")):
            sign, digits = s[0], s[1:]
            if not digits.isdigit():
                raise ValueError(f"Số sản phẩm phải từ 1 đến {n}")
            k = int(sign + digits)
        else:
            if not s.isdigit():
                raise ValueError(f"Số sản phẩm phải từ 1 đến {n}")
            k = int(s)
    else:
        raise ValueError(f"Số sản phẩm phải từ 1 đến {n}")

    if k < 1 or k > n:
        raise ValueError(f"Số sản phẩm phải từ 1 đến {n}")

    sorted_items = merge_sort_items(items)
    return sorted_items[:k]