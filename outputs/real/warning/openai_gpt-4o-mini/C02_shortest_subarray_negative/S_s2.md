To solve the problem of finding the shortest streak of consecutive days in which a runner ran at least K meters in total, we can utilize a two-pointer (or sliding window) technique. This approach allows us to efficiently find the minimum length of a subarray that meets the required sum condition.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We will maintain two pointers, `start` and `end`, which represent the current window of days we are considering. We will also maintain a variable `current_sum` to keep track of the total meters run in the current window.

2. **Expand the Window**: We will expand the `end` pointer to include more days in our current window and add the corresponding meters to `current_sum`.

3. **Check the Condition**: Whenever `current_sum` meets or exceeds K, we will check the length of the current window (from `start` to `end`) and update our minimum length if this window is shorter than any previously found.

4. **Shrink the Window**: After finding a valid window, we will attempt to shrink it from the left by moving the `start` pointer to the right, subtracting the meters run on that day from `current_sum`, and checking again if the condition is still satisfied.

5. **Output the Result**: If we find at least one valid window, we print the minimum length found; otherwise, we print -1.

Here is the complete Python program implementing this logic:

```python
def find_shortest_streak(n, K, meters):
    start = 0
    current_sum = 0
    min_length = float('inf')

    for end in range(n):
        current_sum += meters[end]

        while current_sum >= K:
            min_length = min(min_length, end - start + 1)
            current_sum -= meters[start]
            start += 1

    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    meters = list(map(int, data[2:n+2]))
    
    result = find_shortest_streak(n, K, meters)
    print(result)
```

### Explanation of the Code:
- We read the input values and parse them into the number of days `n`, the required total `K`, and the list of meters run each day.
- The function `find_shortest_streak` implements the two-pointer technique to find the minimum length of the streak.
- We maintain a variable `min_length` initialized to infinity to track the shortest valid streak found.
- The outer loop iterates through each day, expanding the window, while the inner loop checks if the current window meets the requirement and attempts to shrink it if it does.
- Finally, we print the result based on whether we found a valid streak or not.

This solution is efficient with a time complexity of O(n), which is suitable given the constraints.