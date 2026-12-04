To solve the problem of finding the maximum sum of a non-empty contiguous subarray from a list of temperature changes, we can utilize Kadane's Algorithm. This algorithm efficiently computes the maximum sum in linear time, which is suitable given the constraints of the problem.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Start with two variables, `max_current` and `max_global`. The `max_current` keeps track of the maximum sum of the subarray ending at the current position, while `max_global` keeps track of the overall maximum found so far.

2. **Iterate through the array**: For each temperature change, update `max_current` to be the maximum of the current temperature change alone or the sum of `max_current` and the current temperature change. This decision checks whether to start a new subarray or to continue the existing one.

3. **Update global maximum**: After updating `max_current`, check if it is greater than `max_global`. If it is, update `max_global`.

4. **Output the result**: After processing all temperature changes, `max_global` will contain the maximum sum of any contiguous subarray.

Here is the complete Python program implementing this logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])  # Read the number of days
    temperatures = list(map(int, data[1].split()))  # Read the temperature changes
    
    # Initialize variables for Kadane's algorithm
    max_current = temperatures[0]
    max_global = temperatures[0]
    
    # Iterate through the temperature changes starting from the second element
    for i in range(1, n):
        max_current = max(temperatures[i], max_current + temperatures[i])
        if max_current > max_global:
            max_global = max_current
    
    # Output the maximum sum of a contiguous subarray
    print(max_global)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input directly from standard input, which is suitable for competitive programming.
- We parse the number of days and the list of temperature changes.
- We apply Kadane's algorithm to find the maximum sum of a contiguous subarray.
- Finally, we print the result.

### Complexity:
- **Time Complexity**: O(n), where n is the number of days. We make a single pass through the list.
- **Space Complexity**: O(1), as we only use a fixed amount of extra space regardless of the input size. 

This solution is efficient and works well within the given constraints.