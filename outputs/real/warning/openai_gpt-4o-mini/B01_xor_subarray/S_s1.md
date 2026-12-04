To solve the problem of finding the maximum profit from a streak of consecutive days, we can utilize Kadane's Algorithm. This algorithm efficiently computes the maximum sum of a contiguous subarray in linear time, which is suitable given the constraints of the problem.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Start with two variables: `max_current` to keep track of the maximum sum of the current subarray and `max_global` to store the overall maximum found so far.

2. **Iterate through the profits**: For each day's profit:
   - Update `max_current` to be the maximum of the current day's profit alone or the current day's profit added to the previous `max_current`. This decision checks whether to start a new subarray or to continue the existing one.
   - Update `max_global` if `max_current` exceeds it.

3. **Output the result**: After processing all days, `max_global` will contain the maximum profit from any streak of consecutive days.

Here’s the complete Python program implementing this logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])  # Read the number of days
    profits = list(map(int, data[1:n+1]))  # Read the profits for each day
    
    # Initialize variables for Kadane's algorithm
    max_current = profits[0]
    max_global = profits[0]
    
    # Iterate through the profits starting from the second day
    for i in range(1, n):
        max_current = max(profits[i], max_current + profits[i])
        if max_current > max_global:
            max_global = max_current
    
    # Output the maximum profit found
    print(max_global)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially since `n` can be large.
- We initialize `max_current` and `max_global` with the profit of the first day.
- We loop through the profits starting from the second day, updating our current maximum and global maximum as described.
- Finally, we print the maximum profit found.

### Complexity:
- **Time Complexity**: O(n), where n is the number of days. We only make a single pass through the list of profits.
- **Space Complexity**: O(1), since we are using a constant amount of extra space regardless of the input size.

This solution is efficient and handles the constraints provided in the problem statement effectively.