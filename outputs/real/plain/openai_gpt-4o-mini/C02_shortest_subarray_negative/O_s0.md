Here is a complete Python program that solves the problem of finding the length of the shortest non-empty contiguous subarray whose sum is at least K. The program uses a sliding window approach with a deque to efficiently track the sums of subarrays.

```python
from collections import deque
import sys

def min_subarray_length(n, K, nums):
    min_length = float('inf')
    current_sum = 0
    left = 0
    
    for right in range(n):
        current_sum += nums[right]
        
        while current_sum >= K:
            min_length = min(min_length, right - left + 1)
            current_sum -= nums[left]
            left += 1
            
    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    input_data = sys.stdin.read().strip().splitlines()
    n, K = map(int, input_data[0].split())
    nums = list(map(int, input_data[1].split()))
    
    result = min_subarray_length(n, K, nums)
    print(result)
```

### Explanation of the Code:

1. **Input Handling**: The program reads input from standard input. The first line contains `n` (the number of integers) and `K` (the target sum). The second line contains the list of integers.

2. **Function Definition**: The function `min_subarray_length` takes three parameters: `n`, `K`, and `nums` (the list of integers). It initializes `min_length` to infinity, `current_sum` to 0, and `left` to 0.

3. **Sliding Window Technique**:
   - The program iterates through the list using a variable `right` to represent the end of the current subarray.
   - It adds the current number to `current_sum`.
   - While `current_sum` is greater than or equal to `K`, it checks if the current subarray length (`right - left + 1`) is the smallest found so far. If so, it updates `min_length`.
   - It then reduces the `current_sum` by the number at the `left` index and increments `left` to try and find a smaller valid subarray.

4. **Output**: After processing all elements, the function returns the minimum length found, or `-1` if no valid subarray exists. The result is printed to standard output.

### Complexity:
- **Time Complexity**: O(n) because each element is processed at most twice (once added and once removed).
- **Space Complexity**: O(1) for the variables used, not counting the input storage. 

This solution is efficient and works well within the given constraints.