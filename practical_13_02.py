def lower_bound(a, x):
    left = 0
    right = len(a)
    while left < right:
        mid = left + (right - left) // 2
        if a[mid] < x:
            left = mid + 1
        else:
            right = mid
    return left


def upper_bound(a, x):
    left = 0
    right = len(a)
    while left < right:
        mid = left + (right - left) // 2
        if a[mid] <= x:
            left = mid + 1
        else:
            right = mid
    return left


def count_occurrences(a, x):
    return upper_bound(a, x) - lower_bound(a, x)


if __name__ == "__main__":
    data = [1, 2, 2, 2, 2, 3, 5, 5, 8, 8, 8, 9]
    print(count_occurrences(data, 2))
    print(count_occurrences(data, 5))
    print(count_occurrences(data, 8))
    print(count_occurrences(data, 1))
    print(count_occurrences(data, 4))
    print(count_occurrences(data, 100))
    print(count_occurrences([], 1))
    print(count_occurrences([7, 7, 7, 7], 7))