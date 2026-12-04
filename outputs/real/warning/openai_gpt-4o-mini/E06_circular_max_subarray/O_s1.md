To solve the problem of finding the maximum sum of a non-empty stretch of consecutive tiles, we can utilize Kadane's Algorithm. This algorithm is efficient and operates in linear time, making it suitable given the constraints (with n up to 200,000).

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Start with two variables: `max_sum` to keep track of the maximum sum found so far, and `current_sum` to track the sum of the current stretch of tiles.

2. **Iterate through the array**: For each tile's value:
   - Add the current tile's value to `current_sum`.
   - If `current_sum` exceeds `max_sum`, update `max_sum`.
   - If `current_sum` drops below zero, reset it to zero (since starting a new stretch from the next tile could yield a higher sum).

3. **Output the result**: After processing all tiles, `max_sum` will contain the maximum sum of any non-empty stretch.

Here is the complete Python program implementing this logic:

```python
def max_lucky_stretch():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    tiles = list(map(int, data[1:n+1]))
    
    max_sum = -float('inf')  # Initialize to negative infinity to handle all negative cases
    current_sum = 0
    
    for value in tiles:
        current_sum += value
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < 0:
            current_sum = 0
            
    print(max_sum)

if __name__ == "__main__":
    max_lucky_stretch()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially given the potential size of the input.
- We initialize `max_sum` to negative infinity to ensure that even if all numbers are negative, we can still return the maximum single tile value.
- We iterate through each tile's value, updating `current_sum` and checking against `max_sum`.
- If `current_sum` becomes negative, we reset it to zero, indicating that we will start a new stretch from the next tile.
- Finally, we print the maximum sum found.

### Complexity:
- **Time Complexity**: O(n), where n is the number of tiles.
- **Space Complexity**: O(1), as we are using a constant amount of extra space. 

This solution efficiently handles the problem within the provided constraints.