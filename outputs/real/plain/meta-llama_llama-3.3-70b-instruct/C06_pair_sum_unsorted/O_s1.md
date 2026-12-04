```python
def count_pairs(n, k, arr):
    """
    Count the pairs of indices (i, j) with i < j and ai + aj = K.

    Args:
        n (int): The number of integers.
        k (int): The target sum.
        arr (list): A list of integers in non-decreasing order.

    Returns:
        int: The number of pairs.
    """
    count = 0
    left, right = 0, n - 1

    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == k:
            # Count the pairs with the same sum
            left_count = 1
            while left + 1 < right and arr[left] == arr[left + 1]:
                left_count += 1
                left += 1

            right_count = 1
            while right - 1 > left and arr[right] == arr[right - 1]:
                right_count += 1
                right -= 1

            count += left_count * right_count
            left += 1
            right -= 1
        elif current_sum < k:
            left += 1
        else:
            right -= 1

    return count


def main():
    # Read the input
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))

    # Count the pairs
    count = count_pairs(n, k, arr)

    # Print the result
    print(count)


if __name__ == "__main__":
    main()
```