```python
def count_subarrays(n, k, arr):
    """
    Count the non-empty contiguous subarrays whose sum is at most K.

    Args:
        n (int): The number of elements in the array.
        k (int): The maximum sum of the subarray.
        arr (list): The input array.

    Returns:
        int: The number of subarrays whose sum is at most K.
    """
    count = 0
    for i in range(n):
        window_sum = 0
        for j in range(i, n):
            window_sum += arr[j]
            if window_sum <= k:
                count += 1
            else:
                break
    return count

def main():
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    result = count_subarrays(n, k, arr)
    print(result)

if __name__ == "__main__":
    main()
```