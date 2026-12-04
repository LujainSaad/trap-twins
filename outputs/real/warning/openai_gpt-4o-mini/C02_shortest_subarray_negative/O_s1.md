To solve the problem of finding the length of the shortest contiguous subarray whose sum is at least K, we can utilize a sliding window (or two-pointer) technique combined with prefix sums. This approach allows us to efficiently find the required subarray without needing to check every possible subarray, which would be computationally expensive.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We will maintain a running sum of the elements in the current window and two pointers to define the window's boundaries.

2. **Expand the Window**: We will iterate through the array, expanding the right boundary of the window by adding elements to the current sum.

3. **Contract the Window**: Whenever the current sum meets or exceeds K, we will attempt to contract the window from the left to find the shortest possible subarray that still meets the condition.

4. **Track the Minimum Length**: During the contraction phase, we will keep track of the minimum length of any valid subarray found.

5. **Output the Result**: If we find at least one valid subarray, we will print its length; otherwise, we will print -1.

Here's the complete Python program implementing this logic:

```python
def min_subarray_length(n, K, a):
    left = 0
    current_sum = 0
    min_length = float('inf')

    for right in range(n):
        current_sum += a[right]

        while current_sum >= K:
            min_length = min(min_length, right - left + 1)
            current_sum -= a[left]
            left += 1

    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:n+2]))
    
    result = min_subarray_length(n, K, a)
    print(result)
```

### Explanation of the Code:
- We define a function `min_subarray_length` that takes the number of elements `n`, the target sum `K`, and the list of integers `a`.
- We initialize `left` to 0, `current_sum` to 0, and `min_length` to infinity.
- We loop through each element in the array using the `right` pointer. For each element, we add its value to `current_sum`.
- If `current_sum` is greater than or equal to `K`, we enter a while loop to try to minimize the window size by moving the `left` pointer to the right, updating `min_length` accordingly.
- Finally, we check if `min_length` was updated from infinity, and return the result.

### Complexity:
- The time complexity of this approach is O(n) because each element is processed at most twice (once added and once removed).
- The space complexity is O(1) since we are using a fixed amount of extra space regardless of the input size. 

This solution is efficient and works well within the given constraints.