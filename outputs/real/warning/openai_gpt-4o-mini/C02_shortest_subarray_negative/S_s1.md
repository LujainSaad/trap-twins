To solve the problem of finding the shortest streak of consecutive days in which a runner ran at least K meters in total, we can use a sliding window approach. This method allows us to efficiently find the minimum length of a subarray that meets the required sum condition.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We will maintain two pointers (or indices) to represent the current window of days we are considering. We will also keep track of the current sum of meters run within this window.

2. **Expand the Window**: We will expand the right end of the window by moving the right pointer and adding the corresponding day's meters to the current sum.

3. **Contract the Window**: Whenever the current sum meets or exceeds K, we will attempt to shrink the window from the left side by moving the left pointer to the right, while keeping track of the minimum length of the window that satisfies the condition.

4. **Output the Result**: If we find at least one valid window, we will print its length; otherwise, we will print -1.

Here is the complete Python program implementing the above logic:

```python
def find_min_streak(n, K, meters):
    left = 0
    current_sum = 0
    min_length = float('inf')

    for right in range(n):
        current_sum += meters[right]

        while current_sum >= K:
            min_length = min(min_length, right - left + 1)
            current_sum -= meters[left]
            left += 1

    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    meters = list(map(int, data[2:n+2]))
    
    result = find_min_streak(n, K, meters)
    print(result)
```

### Explanation of the Code:
- We define a function `find_min_streak` that takes the number of days `n`, the target sum `K`, and a list of meters run each day.
- We initialize `left` to 0, `current_sum` to 0, and `min_length` to infinity (to represent that we haven't found a valid streak yet).
- We iterate through each day using the `right` pointer, adding the meters of the current day to `current_sum`.
- Whenever `current_sum` is greater than or equal to `K`, we check if the current window length (from `left` to `right`) is the smallest we've found. We then try to reduce the window size by moving `left` to the right and subtracting the corresponding meters from `current_sum`.
- Finally, we check if we found a valid streak and print the result.

### Complexity:
- The time complexity of this solution is O(n) because each element is processed at most twice (once by the right pointer and once by the left pointer).
- The space complexity is O(1) for the pointers and sum, and O(n) for the input storage. 

This approach is efficient and suitable for the given constraints.