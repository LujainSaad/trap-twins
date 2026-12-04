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
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    result = count_subarrays(n, k, arr)
    print(result)

if __name__ == "__main__":
    main()
```

This Python program reads the input from the standard input, processes it, and writes the result to the standard output. The `count_subarrays` function uses a nested loop to generate all possible subarrays and checks if their sum is equal to the target sum `k`. The `main` function reads the input, calls the `count_subarrays` function, and prints the result.