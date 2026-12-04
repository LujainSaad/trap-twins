To solve the problem of finding the maximum sum of a contiguous subarray from a list of temperature changes, we can utilize Kadane's Algorithm. This algorithm efficiently computes the maximum sum in linear time, making it suitable for the input constraints provided.

Here’s a step-by-step breakdown of the approach:

1. **Initialization**: Start with two variables:
   - `max_current`: This keeps track of the maximum sum of the subarray that ends at the current position.
   - `max_global`: This keeps track of the overall maximum sum found so far.

2. **Iterate through the array**: For each temperature change:
   - Update `max_current` to be the maximum of the current temperature change alone or the current temperature change added to `max_current`. This decision checks whether to start a new subarray or to continue the existing one.
   - Update `max_global` if `max_current` exceeds it.

3. **Output the result**: After processing all temperature changes, `max_global` will contain the maximum sum of any contiguous subarray.

Here’s the complete Python program implementing this logic:

```python
def max_temperature_change(n, temperatures):
    max_current = temperatures[0]
    max_global = temperatures[0]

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
    
    result = max_temperature_change(n, temperatures)
    print(result)
```

### Explanation of the Code:
- The function `max_temperature_change` takes the number of days `n` and a list of temperature changes `temperatures`.
- It initializes `max_current` and `max_global` with the first temperature change.
- It then iterates through the list starting from the second element, updating `max_current` and `max_global` as described.
- Finally, the result is printed out.

### Complexity:
- **Time Complexity**: O(n), where n is the number of temperature changes. This is efficient given the constraints.
- **Space Complexity**: O(1), as we are using a constant amount of space regardless of the input size.

This solution effectively finds the maximum sum of any contiguous subarray in the list of temperature changes, adhering to the problem's requirements.