Here's a complete Python program that solves the problem of finding the length of the shortest non-empty contiguous subarray whose sum is at least K. The program uses a sliding window approach with a deque to efficiently track the sums of subarrays.

```python
from collections import deque
import sys

def min_length_subarray_with_sum_at_least_k(n, K, arr):
    # Initialize variables
    min_length = float('inf')
    current_sum = 0
    prefix_sum = [0] * (n + 1)
    
    # Calculate prefix sums
    for i in range(n):
        prefix_sum[i + 1] = prefix_sum[i] + arr[i]
    
    # Use a deque to maintain the indices of the prefix sums
    deq = deque()
    
    for i in range(n + 1):
        # While the current prefix sum minus the smallest prefix sum in the deque is at least K
        while deq and prefix_sum[i] - prefix_sum[deq[0]] >= K:
            min_length = min(min_length, i - deq.popleft())
        
        # Maintain the deque in increasing order of prefix sums
        while deq and prefix_sum[i] <= prefix_sum[deq[-1]]:
            deq.pop()
        
        deq.append(i)
    
    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    input_data = sys.stdin.read().strip().splitlines()
    n, K = map(int, input_data[0].split())
    arr = list(map(int, input_data[1].split()))
    
    result = min_length_subarray_with_sum_at_least_k(n, K, arr)
    print(result)
```

### Explanation of the Code:

1. **Input Handling**: The program reads the input directly from standard input, which is suitable for competitive programming environments.

2. **Prefix Sum Calculation**: We compute the prefix sums of the array to facilitate quick sum calculations of any subarray.

3. **Deque for Indices**: We use a deque to keep track of indices of the prefix sums. This helps us efficiently find the smallest prefix sum that allows us to determine if the current subarray sum meets or exceeds K.

4. **Sliding Window Logic**: For each prefix sum, we check if the difference between the current prefix sum and the smallest prefix sum in the deque is at least K. If it is, we update the minimum length of the subarray.

5. **Output**: Finally, we print the minimum length found, or -1 if no valid subarray exists.

### Complexity:
- The time complexity of this solution is O(n) due to the single pass through the array and the efficient operations on the deque.
- The space complexity is O(n) for storing the prefix sums and the deque. 

This solution is efficient and works within the constraints provided in the problem statement.