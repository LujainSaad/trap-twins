Here's a complete Python program that solves the problem of finding the length of the shortest non-empty contiguous subarray whose sum is at least K. The program uses a sliding window approach with a deque to efficiently track the sums of subarrays.

```python
from collections import deque
import sys

def min_subarray_length(n, K, nums):
    # Initialize variables
    min_length = float('inf')
    current_sum = 0
    left = 0
    
    # Use a sliding window approach
    for right in range(n):
        current_sum += nums[right]
        
        # While the current sum is greater than or equal to K
        while current_sum >= K:
            # Update the minimum length
            min_length = min(min_length, right - left + 1)
            # Move the left pointer to reduce the size of the window
            current_sum -= nums[left]
            left += 1
    
    # If min_length was updated, return it; otherwise, return -1
    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    input_data = sys.stdin.read().splitlines()
    n, K = map(int, input_data[0].split())
    nums = list(map(int, input_data[1].split()))
    
    result = min_subarray_length(n, K, nums)
    print(result)
```

### Explanation of the Code:
1. **Input Handling**: The program reads input directly from standard input. It expects the first line to contain `n` and `K`, and the second line to contain the list of integers.
2. **Sliding Window Technique**: 
   - We maintain a `current_sum` that keeps track of the sum of the current window defined by two pointers: `left` and `right`.
   - As we expand the window by moving the `right` pointer, we add the current number to `current_sum`.
   - Whenever `current_sum` is greater than or equal to `K`, we check if the length of the current window (`right - left + 1`) is the smallest we've found so far.
   - We then try to shrink the window from the left by moving the `left` pointer to see if we can still maintain a sum that is at least `K`.
3. **Output**: After processing all elements, if `min_length` remains unchanged (indicating no valid subarray was found), we return `-1`. Otherwise, we return the minimum length found.

### Complexity:
- The time complexity of this solution is O(n) since each element is processed at most twice (once by the `right` pointer and once by the `left` pointer).
- The space complexity is O(1) since we are using a fixed amount of extra space regardless of the input size.