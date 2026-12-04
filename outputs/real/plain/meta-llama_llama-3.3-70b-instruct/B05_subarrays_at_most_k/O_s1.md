```python
def count_subarrays(n, k, arr):
    """
    Count the non-empty contiguous subarrays whose sum is exactly K.

    Args:
    n (int): The number of elements in the array.
    k (int): The target sum.
    arr (list): The input array.

    Returns:
    int: The number of subarrays with sum exactly K.
    """
    count = 0
    for i in range(n):
        current_sum = 0
        for j in range(i, n):
            current_sum += arr[j]
            if current_sum == k:
                count += 1
    return count

def main():
    # Read input from standard input
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))

    # Count subarrays with sum exactly K
    count = count_subarrays(n, k, arr)

    # Print the result to standard output
    print(count)

if __name__ == "__main__":
    main()
```