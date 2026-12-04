To solve the problem of finding the length of the shortest contiguous subarray whose sum is at least K, we can utilize a sliding window approach combined with a prefix sum technique. This approach allows us to efficiently track the sums of subarrays while maintaining the minimum length that meets the condition.

Here's a step-by-step breakdown of the approach:

1. **Prefix Sum Calculation**: We maintain a running total of the sum of elements as we iterate through the array. This helps us quickly compute the sum of any subarray.

2. **Using a Deque**: We can use a deque (double-ended queue) to store the indices of the prefix sums. This allows us to efficiently find the smallest index that gives us a valid subarray sum.

3. **Iterate Through the Array**: For each element, we update the prefix sum and check if there exists a previous prefix sum such that the difference between the current prefix sum and this previous sum is at least K. If such a prefix sum exists, we calculate the length of the subarray and update our minimum length if this new length is shorter.

4. **Output the Result**: After processing all elements, if we found a valid subarray, we print its length; otherwise, we print -1.

Here is the complete Python program implementing this approach:

```python
from collections import deque
import sys

def min_subarray_length(n, K, nums):
    prefix_sum = 0
    min_length = float('inf')
    prefix_sums = deque()
    prefix_sums.append((0, -1))  # (prefix_sum, index)

    for i in range(n):
        prefix_sum += nums[i]

        # Check if we can find a valid subarray
        while prefix_sums and prefix_sum - prefix_sums[0][0] >= K:
            min_length = min(min_length, i - prefix_sums.popleft()[1])

        # Maintain the deque to keep the smallest prefix sums
        while prefix_sums and prefix_sums[-1][0] >= prefix_sum:
            prefix_sums.pop()

        prefix_sums.append((prefix_sum, i))

    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    nums = list(map(int, data[2:n+2]))

    result = min_subarray_length(n, K, nums)
    print(result)
```

### Explanation of the Code:
- We read the input values and parse them into the required variables.
- The `min_subarray_length` function implements the logic described above.
- We maintain a deque to store the prefix sums along with their indices, ensuring that we can efficiently find the minimum length of the subarray that meets the sum condition.
- Finally, we print the result based on whether we found a valid subarray or not.

### Complexity:
- The time complexity of this solution is O(n) because each element is processed at most twice (once when added and once when removed from the deque).
- The space complexity is O(n) in the worst case due to the storage of prefix sums in the deque. 

This approach is efficient and suitable for the problem constraints, ensuring that we can handle the maximum input sizes within a reasonable time frame.