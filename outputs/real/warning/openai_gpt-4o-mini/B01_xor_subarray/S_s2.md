To solve the problem of finding the maximum total profit over a streak of consecutive days, we can utilize Kadane's Algorithm. This algorithm efficiently computes the maximum sum of a contiguous subarray in linear time, which is suitable given the constraints of the problem.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Start by initializing two variables:
   - `max_current`: This keeps track of the maximum sum of the subarray that ends at the current position.
   - `max_global`: This keeps track of the overall maximum sum found so far.

2. **Iterate through the profits**: For each day's profit:
   - Update `max_current` to be the maximum of the current day's profit alone or the sum of `max_current` and the current day's profit. This decision checks whether to start a new subarray at the current day or to continue the existing one.
   - Update `max_global` if `max_current` exceeds it.

3. **Output the result**: After processing all days, `max_global` will contain the maximum profit of any streak of consecutive days.

Here is the complete Python program implementing this logic:

```python
def max_profit_streak():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    profits = list(map(int, data[1:n+1]))
    
    max_current = profits[0]
    max_global = profits[0]
    
    for i in range(1, n):
        max_current = max(profits[i], max_current + profits[i])
        if max_current > max_global:
            max_global = max_current
            
    print(max_global)

if __name__ == "__main__":
    max_profit_streak()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially since `n` can be large.
- The first line of input gives us `n`, the number of days.
- The second line contains the profits, which we convert into a list of integers.
- We initialize `max_current` and `max_global` with the profit of the first day.
- We loop through the profits starting from the second day, updating `max_current` and `max_global` as described.
- Finally, we print the maximum profit found.

### Complexity:
- **Time Complexity**: O(n), where n is the number of days. We only traverse the list of profits once.
- **Space Complexity**: O(1), since we are using a fixed amount of extra space regardless of the input size.

This solution is efficient and works well within the provided constraints.