To solve the problem of finding the maximum sum of a contiguous subarray from a list of temperature changes over several days, we can utilize Kadane's Algorithm. This algorithm efficiently computes the maximum sum in linear time, making it suitable for the input constraints provided.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Start with two variables, `max_current` and `max_global`. Initialize both to the first element of the array. `max_current` will keep track of the maximum sum of the subarray ending at the current position, while `max_global` will store the overall maximum found so far.

2. **Iterate through the array**: For each element in the array (starting from the second element), update `max_current` to be the maximum of the current element alone or the current element plus `max_current`. This decision checks whether to start a new subarray at the current element or to continue the existing subarray.

3. **Update global maximum**: After updating `max_current`, check if it is greater than `max_global`. If it is, update `max_global`.

4. **Output the result**: After processing all elements, `max_global` will contain the maximum sum of any contiguous subarray.

Here is the complete Python program implementing this logic:

```python
def max_subarray_sum(n, temperatures):
    max_current = max_global = temperatures[0]
    
    for i in range(1, n):
        max_current = max(temperatures[i], max_current + temperatures[i])
        if max_current > max_global:
            max_global = max_current
            
    return max_global

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    temperatures = list(map(int, data[1].split()))
    
    result = max_subarray_sum(n, temperatures)
    print(result)
```

### Explanation of the Code:
- The function `max_subarray_sum` takes the number of days `n` and a list of temperature changes `temperatures`.
- It initializes `max_current` and `max_global` with the first temperature change.
- It iterates through the list starting from the second element, updating `max_current` and `max_global` as described.
- Finally, the result is printed.

### Complexity:
- **Time Complexity**: O(n), where n is the number of days. We traverse the list once.
- **Space Complexity**: O(1), as we only use a fixed amount of extra space regardless of the input size.

This solution is efficient and handles the constraints provided in the problem statement effectively.