```python
def count_pairs(n, k, arr):
    """
    Count the pairs of indices (i, j) with i < j and ai + aj = K.

    Args:
        n (int): The number of integers.
        k (int): The target sum.
        arr (list): A list of integers.

    Returns:
        int: The number of pairs.
    """
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] + arr[j] == k:
                count += 1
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