To solve the problem of finding the shortest contiguous subarray whose sum is at least K, we can utilize a sliding window approach combined with prefix sums. This method allows us to efficiently compute the sums of subarrays while maintaining a record of their lengths.

Here's a step-by-step breakdown of the approach:

1. **Prefix Sum Calculation**: We maintain a running sum of the elements as we iterate through the array. This helps us quickly determine the sum of any subarray.

2. **Using a Deque**: We can use a deque (double-ended queue) to keep track of the indices of the prefix sums. This allows us to efficiently find the smallest subarray that meets the sum requirement.

3. **Iterate through the Array**: For each element, we update the prefix sum and check if there exists a previous prefix sum such that the difference between the current prefix sum and this previous sum is at least K. If such a prefix sum exists, we calculate the length of the subarray and update our minimum length if this new length is shorter.

4. **Output the Result**: After processing all elements, if we found any valid subarray, we print its length; otherwise, we print -1.

Here is the complete Python program implementing this approach:

```python
from collections import deque
import sys

def min_subarray_length(n, K, nums):
    prefix_sum = 0
    min_length = float('inf')
    prefix_sums = deque()  # This will store the indices of the prefix sums
    prefix_sums.append((-1, 0))  # Starting with a prefix sum of 0 at index -1

    for i in range(n):
        prefix_sum += nums[i]

        # While the current prefix sum minus the prefix sum at the front of the deque is >= K
        while prefix_sums and prefix_sum - prefix_sums[0][1] >= K:
            min_length = min(min_length, i - prefix_sums.popleft()[0])

        # Maintain the deque in increasing order of prefix sums
        while prefix_sums and prefix_sums[-1][1] >= prefix_sum:
            prefix_sums.pop()

        prefix_sums.append((i, prefix_sum))

    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    input_data = sys.stdin.read().strip().splitlines()
    n, K = map(int, input_data[0].split())
    nums = list(map(int, input_data[1].split()))
    
    result = min_subarray_length(n, K, nums)
    print(result)
```

### Explanation of the Code:
- We read the input values and initialize necessary variables.
- We maintain a `prefix_sum` to keep track of the cumulative sum as we iterate through the array.
- The `deque` is used to store pairs of indices and their corresponding prefix sums. This helps us efficiently find the minimum length of valid subarrays.
- The while loops check for valid subarrays and maintain the order of prefix sums in the deque.
- Finally, we print the result, which is either the minimum length found or -1 if no valid subarray exists.

This approach is efficient with a time complexity of O(n), making it suitable for the input constraints provided.