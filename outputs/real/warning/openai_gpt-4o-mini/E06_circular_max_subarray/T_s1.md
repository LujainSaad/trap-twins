To solve the problem of finding the maximum sum of a non-empty stretch of consecutive tiles in a circular arrangement, we can break down the solution into a few key steps. Here's how we can approach it:

1. **Understanding the Circular Nature**: Since the tiles are arranged in a circle, a stretch can either be entirely within the array or wrap around from the end back to the beginning.

2. **Kadane's Algorithm**: We can use Kadane's algorithm to find the maximum sum of a subarray in a linear array. This algorithm runs in O(n) time, which is efficient for our input constraints.

3. **Handling Wrap-Around**: To handle the wrap-around case, we can:
   - Calculate the total sum of the array.
   - Use Kadane's algorithm to find the minimum subarray sum.
   - The maximum wrap-around sum can then be calculated as `total_sum - min_subarray_sum`.

4. **Final Decision**: The result will be the maximum of the maximum subarray sum found using Kadane's algorithm and the maximum wrap-around sum.

Here's the complete Python program implementing the above logic:

```python
def max_subarray_sum(arr):
    max_ending_here = arr[0]
    max_so_far = arr[0]
    
    for x in arr[1:]:
        max_ending_here = max(x, max_ending_here + x)
        max_so_far = max(max_so_far, max_ending_here)
    
    return max_so_far

def min_subarray_sum(arr):
    min_ending_here = arr[0]
    min_so_far = arr[0]
    
    for x in arr[1:]:
        min_ending_here = min(x, min_ending_here + x)
        min_so_far = min(min_so_far, min_ending_here)
    
    return min_so_far

def max_lucky_stretch(n, tiles):
    if n == 1:
        return tiles[0]
    
    # Maximum subarray sum using Kadane's algorithm
    max_kadane = max_subarray_sum(tiles)
    
    # Total sum of the array
    total_sum = sum(tiles)
    
    # Minimum subarray sum using Kadane's algorithm
    min_kadane = min_subarray_sum(tiles)
    
    # Maximum wrap-around sum
    max_wrap_around = total_sum - min_kadane
    
    # The result is the maximum of the two cases
    return max(max_kadane, max_wrap_around)

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

n = int(data[0])
tiles = list(map(int, data[1].split()))

# Calculate and print the result
result = max_lucky_stretch(n, tiles)
print(result)
```

### Explanation of the Code:
- The `max_subarray_sum` function implements Kadane's algorithm to find the maximum sum of a contiguous subarray.
- The `min_subarray_sum` function similarly finds the minimum sum of a contiguous subarray.
- The `max_lucky_stretch` function calculates both the maximum subarray sum and the maximum wrap-around sum, then returns the larger of the two.
- The program reads input directly from standard input, which is suitable for competitive programming environments.

This solution efficiently handles the constraints and provides the correct output for the problem statement.