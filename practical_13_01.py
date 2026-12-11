def binary_search(a, x):
    left = 0
    right = len(a) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if a[mid] == x:
            return mid
        if a[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    data = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    print(binary_search(data, 23))
    print(binary_search(data, 2))
    print(binary_search(data, 91))
    print(binary_search(data, 7))
    print(binary_search([], 1))