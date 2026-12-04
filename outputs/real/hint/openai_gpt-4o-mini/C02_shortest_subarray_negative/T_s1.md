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
    dq = deque()
    
    for i in range(n + 1):
        # Check if we can form a valid subarray
        while dq and prefix_sum[i] - prefix_sum[dq[0]] >= K:
            min_length = min(min_length, i - dq.popleft())
        
        # Maintain the deque in increasing order of prefix sums
        while dq and prefix_sum[i] <= prefix_sum[dq[-1]]:
            dq.pop()
        
        dq.append(i)
    
    return min_length if min_length != float('inf') else -1

def main():
    input_data = sys.stdin.read().strip().splitlines()
    n, K = map(int, input_data[0].split())
    arr = list(map(int, input_data[1].split()))
    
    result = min_length_subarray_with_sum_at_least_k(n, K, arr)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads input from standard input. The first line contains `n` (the number of integers) and `K` (the target sum). The second line contains the list of integers.

2. **Prefix Sum Calculation**: We compute the prefix sums of the array. This allows us to quickly calculate the sum of any subarray using the formula:
   \[
   \text{sum}(a[i:j]) = \text{prefix\_sum}[j] - \text{prefix\_sum}[i]
   \]

3. **Deque for Indices**: We use a deque to maintain indices of the prefix sums in increasing order. This helps us efficiently find the shortest subarray that meets the sum requirement.

4. **Finding the Minimum Length**: For each prefix sum, we check if there exists a previous prefix sum such that the difference is at least `K`. If such a prefix sum exists, we calculate the length of the subarray and update the minimum length if it's shorter than previously found lengths.

5. **Output**: Finally, we print the minimum length found, or `-1` if no valid subarray exists.

### Complexity:
- The time complexity is O(n) due to the single pass through the array and efficient operations with the deque.
- The space complexity is O(n) for storing the prefix sums and the deque. 

This solution is efficient and works well within the problem's constraints.