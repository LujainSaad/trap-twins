Here's a complete Python program to solve the problem of finding the length of the shortest non-empty contiguous subarray whose sum is at least K. The program uses a sliding window approach with a prefix sum and a deque to efficiently track the minimum length of the subarray.

```python
from collections import deque
import sys

def min_subarray_length(n, K, nums):
    # Initialize the prefix sum array and the deque
    prefix_sum = [0] * (n + 1)
    for i in range(n):
        prefix_sum[i + 1] = prefix_sum[i] + nums[i]

    min_length = float('inf')
    deq = deque()

    for i in range(n + 1):
        # Maintain the deque to store indices of prefix sums
        while deq and prefix_sum[i] - prefix_sum[deq[0]] >= K:
            min_length = min(min_length, i - deq.popleft())

        # Maintain the increasing order of prefix sums in the deque
        while deq and prefix_sum[i] <= prefix_sum[deq[-1]]:
            deq.pop()
        
        deq.append(i)

    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    input_data = sys.stdin.read().strip().splitlines()
    n, K = map(int, input_data[0].split())
    nums = list(map(int, input_data[1].split()))
    
    result = min_subarray_length(n, K, nums)
    print(result)
```

### Explanation of the Code:
1. **Input Reading**: The program reads the input directly from standard input. The first line contains `n` (the number of integers) and `K` (the target sum). The second line contains the list of integers.

2. **Prefix Sum Calculation**: We compute a prefix sum array where `prefix_sum[i]` represents the sum of the first `i` elements of the input array. This helps in calculating the sum of any subarray efficiently.

3. **Deque for Indices**: We use a deque to maintain indices of the prefix sums. This allows us to efficiently find the minimum length of subarrays that meet the sum requirement.

4. **Finding Minimum Length**: As we iterate through the prefix sums, we check if the difference between the current prefix sum and any earlier prefix sum (stored in the deque) meets or exceeds `K`. If it does, we update the minimum length.

5. **Output**: Finally, we print the minimum length found, or `-1` if no valid subarray exists.

This solution is efficient with a time complexity of O(n), making it suitable for the input constraints provided.