```python
def count_pairs(n, arr):
    """
    Counts the pairs of indices (i, j) with i < j and ai > aj.

    Args:
        n (int): The number of elements in the array.
        arr (list): The input array.

    Returns:
        int: The number of pairs of indices (i, j) with i < j and ai > aj.
    """
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                count += 1
    return count


def main():
    # Read the number of elements
    n = int(input())

    # Read the array
    arr = list(map(int, input().split()))

    # Count the pairs
    pairs_count = count_pairs(n, arr)

    # Print the result
    print(pairs_count)


if __name__ == "__main__":
    main()
```