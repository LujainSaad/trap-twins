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
    seen = {}
    for i, num in enumerate(arr):
        complement = k - num
        if complement in seen:
            count += seen[complement]
        seen[num] = seen.get(num, 0) + 1
    return count

def main():
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    print(count_pairs(n, k, arr))

if __name__ == "__main__":
    main()
```