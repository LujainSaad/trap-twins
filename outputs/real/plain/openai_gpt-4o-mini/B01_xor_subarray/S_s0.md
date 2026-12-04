Here's a complete Python program that solves the problem of finding the maximum total profit of a streak of consecutive days for Sami's shop. The program uses Kadane's algorithm, which efficiently computes the maximum subarray sum in linear time.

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

### Explanation of the Code:

1. **Function Definition**: The function `max_profit_streak` takes two parameters: `n` (the number of days) and `profits` (a list of integers representing the profit for each day).

2. **Initialization**: 
   - `max_current` keeps track of the maximum sum of the current subarray.
   - `max_global` keeps track of the overall maximum sum found.

3. **Iterate Through Profits**: 
   - For each profit starting from the second day, update `max_current` to be either the current day's profit or the sum of `max_current` and the current day's profit (this checks whether to start a new streak or continue the current one).
   - If `max_current` exceeds `max_global`, update `max_global`.

4. **Input Handling**: 
   - The program reads all input at once and splits it into lines.
   - The first line contains the number of days, and the second line contains the profits.

5. **Output**: Finally, the program prints the maximum profit streak found.

### Usage:
To run this program, you would typically provide input through standard input. For example, you can run it in a terminal and provide the input directly or redirect from a file.