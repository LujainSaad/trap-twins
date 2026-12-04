```python
def count_pairs(n, k, arr):
    """
    Counts the pairs of indices (i, j) with i < j and ai + aj = K.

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

However, the above solution has a flaw. The `index()` method returns the index of the first occurrence of the specified element. If there are duplicate elements in the array, this can lead to incorrect results.

A better solution would be to use a dictionary to store the indices of the elements we have seen so far. Here is the corrected code:

```python
def count_pairs(n, k, arr):
    """
    Counts the pairs of indices (i, j) with i < j and ai + aj = K.

    Args:
    n (int): The number of integers.
    k (int): The target sum.
    arr (list): A list of integers.

    Returns:
    int: The number of pairs.
    """
    count = 0
    seen = {}

    for i in range(n):
        complement = k - arr[i]
        if complement in seen:
            for j in seen[complement]:
                if j < i:
                    count += 1
        if arr[i] not in seen:
            seen[arr[i]] = [i]
        else:
            seen[arr[i]].append(i)

    return count

def main():
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    print(count_pairs(n, k, arr))

if __name__ == "__main__":
    main()
```

This solution correctly handles duplicate elements in the array and has a time complexity of O(n).