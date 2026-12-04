To solve the problem of counting the number of ways an inspector can pick a non-empty run of consecutive bus stops such that the total number of tickets sold equals exactly K, we can use a two-pointer (or sliding window) technique. This approach is efficient and suitable given the constraints.

Here's a step-by-step breakdown of the solution:

1. **Input Reading**: We will read the number of stops `n` and the target ticket count `K`, followed by the list of tickets sold at each stop.

2. **Two-Pointer Technique**: We will maintain a window defined by two pointers (`start` and `end`). The `end` pointer will expand the window by moving to the right, while the `start` pointer will contract the window from the left when the sum of tickets in the window exceeds `K`.

3. **Counting Valid Windows**: For each position of the `end` pointer, we will check if the sum of tickets from `start` to `end` equals `K`. If it does, we will count this as a valid way. If the sum exceeds `K`, we will move the `start` pointer to reduce the sum.

4. **Output the Result**: Finally, we will print the total count of valid windows.

Here is the complete Python program implementing the above logic:

```python
def count_ways_to_pick_stops(n, K, tickets):
    start = 0
    current_sum = 0
    count = 0
    
    for end in range(n):
        current_sum += tickets[end]
        
        while current_sum > K and start <= end:
            current_sum -= tickets[start]
            start += 1
        
        if current_sum == K:
            # Count all valid starting points for the current end
            temp_start = start
            while temp_start <= end and current_sum == K:
                count += 1
                current_sum -= tickets[temp_start]
                temp_start += 1
            # Restore current_sum for the next iteration
            current_sum += tickets[start - 1]  # Add back the last removed ticket
    
    return count

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
K = int(data[1])
tickets = list(map(int, data[2:n+2]))

# Get the result
result = count_ways_to_pick_stops(n, K, tickets)

# Print the result
print(result)
```

### Explanation of the Code:
- We define a function `count_ways_to_pick_stops` that takes the number of stops `n`, the target `K`, and the list of tickets sold.
- We initialize `start` to 0, `current_sum` to 0, and `count` to keep track of valid runs.
- We iterate through each stop using the `end` pointer, adding the ticket count to `current_sum`.
- If `current_sum` exceeds `K`, we increment the `start` pointer to reduce the sum.
- Whenever `current_sum` equals `K`, we count all valid starting points from `start` to `end`.
- Finally, we read the input, call the function, and print the result.

This solution efficiently counts the valid runs in linear time, making it suitable for the input size constraints.