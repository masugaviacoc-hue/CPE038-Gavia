menu = ['Home', ['Products', ['Laptops', 'Phones'], 'Services'], 'About', ['Help', ['FAQ']]]
data = [3, 8, 15, 21, 34, 42, 57, 63]


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def count_items(menu):
    total = 0
    for item in menu:
        if isinstance(item, list):
            total += count_items(item)
        else:
            total += 1
    return total


def depth(menu):
    max_sub_depth = 0
    for item in menu:
        if isinstance(item, list):
            sub_depth = depth(item)
            if sub_depth > max_sub_depth:
                max_sub_depth = sub_depth
    return 1 + max_sub_depth


def binary_search(data, target, low, high):
    if low > high:
        print(f"  low={low}, high={high}, mid=None (base case: not found)")
        return -1

    mid = (low + high) // 2
    print(f"  low={low}, high={high}, mid={mid} (data[mid]={data[mid]})")

    if data[mid] == target:
        return mid
    elif target < data[mid]:
        return binary_search(data, target, low, mid - 1)
    else:
        return binary_search(data, target, mid + 1, high)


if __name__ == "__main__":
    print("factorial(4):", factorial(4))
    print("count_items(menu):", count_items(menu))
    print("depth(menu):", depth(menu))

    print("\nbinary_search for 34:")
    result_34 = binary_search(data, 34, 0, len(data) - 1)
    print("  Result:", result_34)

    print("\nbinary_search for 40:")
    result_40 = binary_search(data, 40, 0, len(data) - 1)
    print("  Result:", result_40)
