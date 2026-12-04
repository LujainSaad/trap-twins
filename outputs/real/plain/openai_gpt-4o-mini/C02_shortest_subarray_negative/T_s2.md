Here is a complete Python program that solves the problem of finding the length of the shortest non-empty contiguous subarray whose sum is at least K. The program uses a sliding window approach combined with a deque to efficiently track the sums of subarrays.

```python
from collections import deque
import sys

def min_subarray_length(n, K, nums):
    # Initialize variables
    min_length = float('inf')
    current_sum = 0
    prefix_sum = [0] * (n + 1)
    
    # Calculate prefix sums
    for i in range(n):
        prefix_sum[i + 1] = prefix_sum[i] + nums[i]
    
    # Deque to store indices of the prefix sums
    dq = deque()
    
    for i in range(n + 1):
        # While the current prefix sum minus the smallest prefix sum in the deque is at least K
        while dq and prefix_sum[i] - prefix_sum[dq[0]] >= K:
            min_length = min(min_length, i - dq.popleft())
        
        # Maintain the deque in increasing order of prefix sums
        while dq and prefix_sum[i] <= prefix_sum[dq[-1]]:
            dq.pop()
        
        dq.append(i)
    
    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    nums = list(map(int, data[2:n + 2]))
    
    result = min_subarray_length(n, K, nums)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads input directly from standard input, which is suitable for competitive programming environments.
2. **Prefix Sum Calculation**: We compute the prefix sums of the array to facilitate quick sum calculations of any subarray.
3. **Deque for Indices**: We use a deque to maintain indices of the prefix sums in increasing order. This helps in efficiently finding the smallest prefix sum that allows us to achieve a subarray sum of at least K.
4. **Finding Minimum Length**: As we iterate through the prefix sums, we check if the difference between the current prefix sum and the smallest prefix sum in the deque meets or exceeds K. If it does, we calculate the length of the subarray and update the minimum length if necessary.
5. **Output**: Finally, we print the minimum length found or -1 if no valid subarray exists.

This solution is efficient with a time complexity of O(n), making it suitable for the input constraints provided.