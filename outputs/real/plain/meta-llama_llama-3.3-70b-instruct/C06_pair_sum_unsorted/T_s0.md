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
    seen = set()
    pairs = set()

    for i in range(n):
        complement = k - arr[i]
        if complement in seen:
            # Sort the pair to avoid duplicates
            pair = tuple(sorted((i, arr.index(complement))))
            if pair not in pairs:
                pairs.add(pair)
                count += 1
        seen.add(arr[i])

    return count


def main():
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    print(count_pairs(n, k, arr))


if __name__ == "__main__":
    main()
```