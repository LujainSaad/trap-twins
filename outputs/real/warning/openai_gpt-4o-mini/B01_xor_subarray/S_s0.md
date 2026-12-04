To solve the problem of finding the maximum profit from a streak of consecutive days, we can utilize Kadane's Algorithm. This algorithm efficiently computes the maximum sum of a contiguous subarray in linear time, which is suitable given the constraints of the problem.

Here's a breakdown of the approach:

1. **Initialization**: We start by initializing two variables: `max_current` to keep track of the maximum sum of the subarray ending at the current position, and `max_global` to store the overall maximum found so far.

2. **Iterate through the profits**: For each day's profit:
   - Update `max_current` to be the maximum of the current day's profit alone or the sum of `max_current` and the current day's profit. This decision checks whether to start a new subarray at the current day or to continue the existing one.
   - Update `max_global` if `max_current` exceeds it.

3. **Output the result**: After processing all days, `max_global` will contain the maximum profit from any streak of consecutive days.

Here is the complete Python program implementing this logic:

```python
def max_profit_streak(n, profits):
    max_current = profits[0]
    max_global = profits[0]
    
    for i in range(1, n):
        max_current = max(profits[i], max_current + profits[i])
        if max_current > max_global:
            max_global = max_current
    
    return max_global

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    profits = list(map(int, data[1].split()))
    
    result = max_profit_streak(n, profits)
    print(result)
```

### Explanation of the Code:
- The function `max_profit_streak` takes the number of days `n` and a list of profits.
- It initializes `max_current` and `max_global` with the first day's profit.
- It then iterates through the profits starting from the second day, updating `max_current` and `max_global` as described.
- Finally, it returns the maximum profit found.

### Input/Output:
- The program reads from standard input, which is suitable for competitive programming environments.
- It prints the maximum profit directly to standard output.

### Complexity:
- **Time Complexity**: O(n), where n is the number of days, since we only make a single pass through the list of profits.
- **Space Complexity**: O(1), as we are using a constant amount of extra space regardless of the input size. 

This solution efficiently handles the constraints provided in the problem statement.