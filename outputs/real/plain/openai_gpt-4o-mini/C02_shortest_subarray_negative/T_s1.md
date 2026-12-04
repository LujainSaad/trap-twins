Here's a complete Python program that solves the problem of finding the length of the shortest non-empty contiguous subarray whose sum is at least K. The program uses a sliding window approach combined with a prefix sum and a deque to efficiently find the solution.

```python
from collections import deque
import sys

def min_subarray_length(n, K, nums):
    # Initialize the prefix sum array and a deque to store indices
    prefix_sum = [0] * (n + 1)
    for i in range(1, n + 1):
        prefix_sum[i] = prefix_sum[i - 1] + nums[i - 1]

    min_length = float('inf')
    deq = deque()

    for i in range(n + 1):
        # Maintain the deque to find the smallest index with a valid prefix sum
        while deq and prefix_sum[i] - prefix_sum[deq[0]] >= K:
            min_length = min(min_length, i - deq.popleft())
        
        # Maintain the deque in increasing order of prefix sums
        while deq and prefix_sum[i] <= prefix_sum[deq[-1]]:
            deq.pop()
        
        deq.append(i)

    return min_length if min_length != float('inf') else -1

def main():
    input_data = sys.stdin.read().strip().splitlines()
    n, K = map(int, input_data[0].split())
    nums = list(map(int, input_data[1].split()))
    
    result = min_subarray_length(n, K, nums)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
1. **Input Handling**: The program reads input directly from standard input, which is suitable for competitive programming. It splits the input into lines and processes them accordingly.

2. **Prefix Sum Calculation**: The prefix sum array is constructed to allow quick calculation of subarray sums. The `prefix_sum[i]` holds the sum of the first `i` elements.

3. **Deque for Indices**: A deque is used to maintain indices of the prefix sums in a way that allows us to quickly find the smallest index `j` such that the sum of the subarray from `j` to `i` is at least `K`.

4. **Finding Minimum Length**: As we iterate through the prefix sums, we check if the difference between the current prefix sum and the prefix sum at the front of the deque meets or exceeds `K`. If it does, we calculate the length of the subarray and update the minimum length if this new length is smaller.

5. **Output**: Finally, the program prints the minimum length found or `-1` if no valid subarray exists.

### Complexity:
- The time complexity of this solution is O(n) due to the single pass through the array and the efficient operations on the deque.
- The space complexity is O(n) for storing the prefix sums and the deque.