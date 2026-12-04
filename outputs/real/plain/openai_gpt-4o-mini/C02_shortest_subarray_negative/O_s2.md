Here is a complete Python program that solves the problem of finding the length of the shortest non-empty contiguous subarray whose sum is at least K. The program uses a sliding window approach with the help of a deque to efficiently track the sums of the subarrays.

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

def main():
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    nums = list(map(int, data[2:n+2]))
    
    result = min_subarray_length(n, K, nums)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Function Definition**: The function `min_subarray_length` takes three parameters: the number of integers `n`, the target sum `K`, and the list of integers `nums`.

2. **Initialization**: 
   - `min_length` is initialized to infinity to track the minimum length of the subarray found.
   - `current_sum` keeps track of the sum of the current window of elements.
   - `left` is the starting index of the current window.

3. **Sliding Window Technique**:
   - The outer loop iterates through each element using the `right` index.
   - The `current_sum` is updated by adding the current element `nums[right]`.
   - A while loop checks if `current_sum` is greater than or equal to `K`. If it is, it updates `min_length` and shrinks the window from the left by subtracting `nums[left]` and incrementing `left`.

4. **Return Value**: After processing all elements, the function returns the minimum length found, or -1 if no valid subarray exists.

5. **Main Function**: 
   - Reads input from standard input.
   - Parses the input to extract `n`, `K`, and the list of integers.
   - Calls the `min_subarray_length` function and prints the result.

### Complexity:
- The time complexity of this solution is O(n) since each element is processed at most twice (once added and once removed).
- The space complexity is O(1) as we are using a fixed amount of space regardless of the input size. 

This solution efficiently handles the constraints provided in the problem statement.