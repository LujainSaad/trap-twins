To solve the problem of finding the maximum sum of a non-empty stretch of consecutive tiles, we can use Kadane's algorithm. This algorithm efficiently computes the maximum sum of a contiguous subarray in linear time, which is suitable given the constraints of the problem.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Start with two variables, `max_sum` to keep track of the maximum sum found so far, and `current_sum` to track the sum of the current subarray.

2. **Iterate through the array**: For each number in the array:
   - Add the current number to `current_sum`.
   - If `current_sum` exceeds `max_sum`, update `max_sum`.
   - If `current_sum` drops below zero, reset it to zero (since starting a new subarray might yield a higher sum).

3. **Output the result**: After processing all numbers, `max_sum` will contain the maximum sum of any contiguous subarray.

Here is the complete Python program implementing this logic:

```python
def max_lucky_stretch():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    a = list(map(int, data[1:n+1]))
    
    max_sum = -float('inf')  # Start with the smallest possible value
    current_sum = 0
    
    for number in a:
        current_sum += number
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < 0:
            current_sum = 0
    
    print(max_sum)

if __name__ == "__main__":
    max_lucky_stretch()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially since `n` can be large.
- We initialize `max_sum` to negative infinity to ensure that any sum we calculate will be larger initially.
- We loop through each number in the list, updating `current_sum` and checking if it exceeds `max_sum`.
- If `current_sum` becomes negative, we reset it to zero to start a new potential subarray.
- Finally, we print the maximum sum found.

### Complexity:
- **Time Complexity**: O(n), where n is the number of tiles. We make a single pass through the list.
- **Space Complexity**: O(1), as we are using a constant amount of extra space regardless of the input size. 

This approach efficiently finds the maximum sum of any contiguous subarray, adhering to the constraints provided.