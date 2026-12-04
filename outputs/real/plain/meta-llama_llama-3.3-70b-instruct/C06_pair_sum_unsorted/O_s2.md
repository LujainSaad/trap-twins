```python
def count_pairs(n, k, arr):
    """
    Counts the pairs of indices (i, j) with i < j and ai + aj = K.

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
            # Count the pairs
            count +=1      left +=1     right -= 1
        elif current_sum < k:
            left += 1
        else:
            right -= 1

    return count


def main():
    # Read input
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))

    # Count pairs
    pairs = count_pairs(n, k, arr)

    # Print result
    print(pairs)


if __name__ == "__main__":
    main()
```