```python
import sys

def count_subarrays(n, k, arr):
    """
    Count the non-empty contiguous subarrays whose sum is at most K.

    Args:
    n (int): The number of elements in the array.
    k (int): The maximum sum of subarrays.
    arr (list): The input array.

    Returns:
    int: The number of subarrays whose sum is at most K.
    """
    count = 0
    for i in range(n):
        total = 0
        for j in range(i, n):
            total += arr[j]
            if total <= k:
                count += 1
            else:
                break
    return count

def main():
    # Read input from standard input
    n, k = map(int, sys.stdin.readline().split())
    arr = list(map(int, sys.stdin.readline().split()))

    # Count subarrays
    count = count_subarrays(n, k, arr)

    # Print result to standard output
    print(count)

if __name__ == "__main__":
    main()
```