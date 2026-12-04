Here is a complete Python program that solves the problem of finding the maximum total profit of a streak of consecutive days for Sami's shop:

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
1. **Function Definition**: The function `max_profit_streak` takes two arguments: `n`, the number of days, and `profits`, a list of integers representing the profit for each day.
2. **Initialization**: We initialize two variables, `max_current` and `max_global`, to the profit of the first day. These will keep track of the maximum profit of the current streak and the overall maximum profit found so far, respectively.
3. **Iterate Through Profits**: We loop through the profits starting from the second day. For each day's profit, we update `max_current` to be the maximum of the current day's profit alone or the current day's profit plus the previous `max_current`. This effectively checks if we should start a new streak or continue the existing one.
4. **Update Global Maximum**: If the `max_current` exceeds `max_global`, we update `max_global`.
5. **Return Result**: After processing all days, we return `max_global`, which contains the maximum profit of any streak of consecutive days.
6. **Input Handling**: The program reads input from standard input, which is suitable for competitive programming environments. It splits the input into lines and processes them accordingly.
7. **Output**: Finally, it prints the result.

This implementation efficiently computes the maximum profit in O(n) time, making it suitable for the input size constraints.