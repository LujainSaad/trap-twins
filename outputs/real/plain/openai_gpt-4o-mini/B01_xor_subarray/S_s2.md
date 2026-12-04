Here's a complete Python program that solves the problem of finding the maximum profit from a streak of consecutive days. This implementation uses Kadane's algorithm, which efficiently computes the maximum sum of a contiguous subarray in linear time.

```python
def max_profit_streak(n, profits):
    max_current = max_global = profits[0]
    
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

### Explanation:
1. **Function Definition**: The function `max_profit_streak` takes two arguments: the number of days `n` and a list of daily profits.
2. **Initialization**: We initialize two variables, `max_current` and `max_global`, to the profit of the first day.
3. **Iterate through Profits**: We loop through the profits starting from the second day:
   - Update `max_current` to be the maximum of the current day's profit or the sum of `max_current` and the current day's profit. This checks whether to start a new streak or to continue the existing one.
   - If `max_current` exceeds `max_global`, we update `max_global`.
4. **Return the Result**: After processing all days, `max_global` will contain the maximum profit of any streak.
5. **Input Handling**: The program reads input from standard input, splits it into lines, and processes it accordingly.
6. **Output**: Finally, it prints the result.

### Complexity:
- **Time Complexity**: O(n), where n is the number of days, since we only make a single pass through the list of profits.
- **Space Complexity**: O(1), as we are using a constant amount of space for variables. 

This program efficiently computes the desired maximum profit for Sami's shop.