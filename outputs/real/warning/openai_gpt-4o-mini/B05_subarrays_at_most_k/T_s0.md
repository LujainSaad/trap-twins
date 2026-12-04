To solve the problem of counting the number of non-empty contiguous subarrays whose sum is at most K, we can utilize the two-pointer (or sliding window) technique. This approach allows us to efficiently explore the subarrays without needing to explicitly generate all possible subarrays, which would be computationally expensive.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We will maintain two pointers, `start` and `end`, which will represent the current window of the subarray we are examining. We will also maintain a variable `current_sum` to keep track of the sum of the elements in the current window.

2. **Expanding the Window**: We will iterate through the array using the `end` pointer. For each position of `end`, we will add the current element to `current_sum`.

3. **Contracting the Window**: If `current_sum` exceeds K, we will increment the `start` pointer to reduce the size of the window until `current_sum` is less than or equal to K.

4. **Counting Valid Subarrays**: For each position of `end`, if the current window (from `start` to `end`) is valid (i.e., `current_sum` ≤ K), then all subarrays ending at `end` and starting from any index between `start` and `end` are valid. The number of such subarrays is `(end - start + 1)`.

5. **Output the Result**: Finally, we will sum up all valid subarrays counted during the iteration and print the result.

Here is the complete Python program implementing this logic:

```python
def count_subarrays_with_sum_at_most_k(n, K, arr):
    start = 0
    current_sum = 0
    count = 0

    for end in range(n):
        current_sum += arr[end]

        while current_sum > K and start <= end:
            current_sum -= arr[start]
            start += 1

        # All subarrays from start to end are valid
        count += (end - start + 1)

    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:n+2]))

    result = count_subarrays_with_sum_at_most_k(n, K, arr)
    print(result)
```

### Explanation of the Code:
- We read the input values for `n` and `K`, and the array `arr`.
- The function `count_subarrays_with_sum_at_most_k` implements the two-pointer technique to count the valid subarrays.
- The main block reads the input, calls the function, and prints the result.

### Complexity:
- The time complexity of this approach is O(n) since each element is processed at most twice (once when added and once when removed).
- The space complexity is O(1) since we are using a fixed amount of extra space regardless of the input size. 

This solution is efficient and works well within the given constraints.