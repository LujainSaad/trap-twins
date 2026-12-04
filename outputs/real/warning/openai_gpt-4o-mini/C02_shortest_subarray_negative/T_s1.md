To solve the problem of finding the length of the shortest contiguous subarray whose sum is at least K, we can utilize a sliding window (or two-pointer) technique combined with prefix sums. This approach allows us to efficiently track the sum of elements in the current window and adjust the window size dynamically to find the minimum length that meets the requirement.

Here's a step-by-step breakdown of the approach:

1. **Prefix Sum Calculation**: We'll maintain a running sum of the elements as we iterate through the array. This helps us quickly calculate the sum of any subarray.

2. **Using a Deque**: We'll use a deque to store the indices of the prefix sums. This allows us to efficiently find the smallest subarray that meets the sum requirement by checking the difference between the current prefix sum and previous sums stored in the deque.

3. **Iterate Through the Array**: For each element, we update the prefix sum and check if there exists a previous prefix sum such that the difference meets or exceeds K. If it does, we calculate the length of the subarray and update our minimum length if this new length is shorter.

4. **Output the Result**: After processing all elements, if we found a valid subarray, we print its length; otherwise, we print -1.

Here is the complete Python program implementing this approach:

```python
from collections import deque
import sys

def min_subarray_length(n, K, a):
    prefix_sum = 0
    min_length = float('inf')
    prefix_sums = deque()
    prefix_sums.append((0, -1))  # (prefix_sum, index)

    for i in range(n):
        prefix_sum += a[i]

        # Check if we can find a valid subarray
        while prefix_sums and prefix_sum - prefix_sums[0][0] >= K:
            min_length = min(min_length, i - prefix_sums.popleft()[1])

        # Maintain the deque in increasing order of prefix sums
        while prefix_sums and prefix_sum <= prefix_sums[-1][0]:
            prefix_sums.pop()

        prefix_sums.append((prefix_sum, i))

    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:n+2]))
    
    result = min_subarray_length(n, K, a)
    print(result)
```

### Explanation of the Code:
- We read the input values and parse them into integers.
- The `min_subarray_length` function implements the logic described above.
- We maintain a deque to store prefix sums and their corresponding indices.
- We check for valid subarrays by comparing the current prefix sum with the sums stored in the deque.
- Finally, we print the result based on whether we found a valid subarray or not.

This solution is efficient with a time complexity of O(n), making it suitable for the input limits provided in the problem statement.