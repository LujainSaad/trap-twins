Here's a complete Python program that solves the problem of finding the length of the shortest non-empty contiguous subarray whose sum is at least K. The program uses a sliding window approach with a deque to efficiently track the sums of subarrays.

```python
from collections import deque
import sys

def min_subarray_length(n, K, nums):
    # Initialize variables
    min_length = float('inf')
    current_sum = 0
    prefix_sums = [0] * (n + 1)
    
    # Build the prefix sums
    for i in range(n):
        prefix_sums[i + 1] = prefix_sums[i] + nums[i]
    
    # Use a deque to maintain the indices of the prefix sums
    deq = deque()
    
    for i in range(n + 1):
        # Check if we can form a valid subarray
        while deq and prefix_sums[i] - prefix_sums[deq[0]] >= K:
            min_length = min(min_length, i - deq.popleft())
        
        # Maintain the deque in increasing order of prefix sums
        while deq and prefix_sums[i] <= prefix_sums[deq[-1]]:
            deq.pop()
        
        deq.append(i)
    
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
1. **Input Handling**: The program reads all input at once and splits it into manageable parts. The first two values are `n` (number of integers) and `K` (the target sum), followed by the list of integers.

2. **Prefix Sums**: We calculate the prefix sums of the input array. This allows us to quickly compute the sum of any subarray.

3. **Deque for Indices**: We use a deque to keep track of the indices of the prefix sums. This helps in efficiently finding the shortest subarray that meets the sum condition.

4. **Main Logic**:
   - For each prefix sum, we check if there exists a previous prefix sum such that the difference is at least `K`. If such a prefix sum exists, we calculate the length of the subarray and update the minimum length found.
   - We maintain the deque to ensure that it only contains indices of prefix sums in increasing order, which helps in efficiently finding valid subarrays.

5. **Output**: Finally, the program prints the minimum length found or `-1` if no valid subarray exists.

This solution is efficient with a time complexity of O(n), making it suitable for the input constraints.