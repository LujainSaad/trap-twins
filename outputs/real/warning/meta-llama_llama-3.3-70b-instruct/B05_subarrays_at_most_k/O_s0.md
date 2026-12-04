```python
def count_subarrays_with_sum_k(n, k, arr):
    """
    Count the non-empty contiguous subarrays whose sum is exactly K.

    Args:
    n (int): The number of elements in the array.
    k (int): The target sum.
    arr (list): The input array.

    Returns:
    int: The number of subarrays with sum K.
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
    result = count_subarrays_with_sum_k(n, k, arr)
    print(result)

if __name__ == "__main__":
    main()
```

This Python program reads the input from the standard input, processes it, and writes the result to the standard output. It defines a function `count_subarrays_with_sum_k` to count the non-empty contiguous subarrays whose sum is exactly K. The `main` function reads the input, calls the `count_subarrays_with_sum_k` function, and prints the result. The program uses a brute-force approach with two nested loops to check all possible subarrays. 

However, this approach has a time complexity of O(n^2), which may not be efficient for large inputs. A more efficient approach would be to use a prefix sum array and a hashmap to store the cumulative sums and their frequencies, which would reduce the time complexity to O(n). 

Here's an optimized version of the program:

```python
def count_subarrays_with_sum_k(n, k, arr):
    count = 0
    prefix_sum = 0
    sum_freq = {0: 1}
    for num in arr:
        prefix_sum += num
        if prefix_sum - k in sum_freq:
            count += sum_freq[prefix_sum - k]
        sum_freq[prefix_sum] = sum_freq.get(prefix_sum, 0) + 1
    return count

def main():
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    result = count_subarrays_with_sum_k(n, k, arr)
    print(result)

if __name__ == "__main__":
    main()
```

This optimized version uses a prefix sum array and a hashmap to store the cumulative sums and their frequencies. It iterates through the array only once, making it more efficient for large inputs.