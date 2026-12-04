```python
def count_pairs(n, arr):
    """
    Count the pairs of indices (i, j) with i < j and ai > aj.

    Args:
        n (int): The number of elements in the array.
        arr (list): The array of integers.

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

    # Read the array of integers
    arr = list(map(int, input().split()))

    # Count the pairs of indices (i, j) with i < j and ai > aj
    count = count_pairs(n, arr)

    # Print the result
    print(count)


if __name__ == "__main__":
    main()
```