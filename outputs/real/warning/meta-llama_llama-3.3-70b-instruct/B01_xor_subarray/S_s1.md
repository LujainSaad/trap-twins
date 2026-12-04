```python
def max_streak_profit(n, profits):
    """
    This function calculates the maximum possible profit that can be achieved 
    by choosing a streak of one or more consecutive days.

    Args:
        n (int): The number of days.
        profits (list): A list of integers representing the profit on each day.

    Returns:
        int: The largest total profit of a streak of consecutive days.
    """
    max_current = max_global = profits[0]
    for i in range(1, n):
        # Update the maximum current profit by choosing the maximum between 
        # the current profit and the sum of the current profit and the previous 
        # maximum current profit.
        max_current = max(profits[i], max_current + profits[i])
        
        # Update the maximum global profit if the current maximum profit is 
        # greater than the global maximum profit.
        if max_current > max_global:
            max_global = max_current
    
    return max_global

# Read the number of days
n = int(input())

# Read the profits for each day
profits = list(map(int, input().split()))

# Calculate and print the maximum possible profit
print(max_streak_profit(n, profits))
```