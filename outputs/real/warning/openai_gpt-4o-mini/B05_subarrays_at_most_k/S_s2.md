To solve the problem of counting the number of ways an inspector can pick a non-empty run of consecutive bus stops such that the total number of tickets sold in that run equals exactly K, we can use a two-pointer (or sliding window) technique. This approach is efficient and well-suited for the constraints provided.

Here's how we can approach the problem:

1. **Understanding the Input and Output**:
   - We have `n` stops and an integer `K` which represents the exact number of tickets we want to count.
   - We also have an array `a` of size `n` where each element represents the number of tickets sold at each stop.

2. **Using a Two-Pointer Technique**:
   - We can maintain a running sum of tickets sold as we iterate through the array.
   - We will use two pointers: one to denote the start of the current segment and the other to denote the end.
   - As we expand the end pointer, we will keep track of the sum of tickets. If the sum exceeds `K`, we will move the start pointer to reduce the sum.
   - Whenever the sum equals `K`, we can count how many valid segments end at the current end pointer.

3. **Counting Valid Segments**:
   - When we find a segment that sums to `K`, we can count how many segments can be formed by varying the start pointer while keeping the end pointer fixed.

Here's the complete Python program implementing this logic:

```python
def count_ways(n, K, a):
    count = 0
    current_sum = 0
    start = 0
    
    for end in range(n):
        current_sum += a[end]
        
        while current_sum > K and start <= end:
            current_sum -= a[start]
            start += 1
        
        if current_sum == K:
            # Count how many ways we can form segments ending at `end`
            # We need to find how many starts can lead to this sum
            temp_start = start
            while temp_start <= end and current_sum == K:
                count += 1
                current_sum -= a[temp_start]
                temp_start += 1
            
            # Restore current_sum for the next iteration
            current_sum = sum(a[start:end+1])
    
    return count

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
K = int(data[1])
a = list(map(int, data[2:n+2]))

# Calculate and print the result
result = count_ways(n, K, a)
print(result)
```

### Explanation of the Code:
- We read the input values for `n`, `K`, and the list of ticket sales `a`.
- The `count_ways` function implements the two-pointer technique to find all valid segments.
- We maintain a `current_sum` to track the sum of tickets in the current segment defined by the pointers.
- When we find a segment that sums to `K`, we count how many valid starting points exist for that segment.
- Finally, we print the total count of valid segments.

### Complexity:
- The time complexity of this approach is O(n), which is efficient given the constraints (up to 200,000 stops). The space complexity is O(1) since we are using a constant amount of extra space.