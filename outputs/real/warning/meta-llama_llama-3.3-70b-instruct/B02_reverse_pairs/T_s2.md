```python
def count_pairs(n, arr):
    """
    Count the pairs of indices (i, j) with i < j and ai > 2*aj.

    Args:
        n (int): The number of elements in the array.
        arr (list): The array of integers.

    Returns:
        int: The number of pairs that satisfy the condition.
    """
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] > 2 * arr[j]:
                count += 1
    return count


def main():
    # Read the number of elements
    n = int(input())

    # Read the array of integers
    arr = list(map(int, input().split()))

    # Count the pairs
    pairs_count = count_pairs(n, arr)

    # Print the result
    print(pairs_count)


if __name__ == "__main__":
    main()
```