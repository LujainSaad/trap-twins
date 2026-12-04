To solve the problem of counting the number of ways an inspector can pick a non-empty run of consecutive bus stops such that the total number of tickets sold in that run equals exactly K, we can utilize a two-pointer (or sliding window) technique combined with a prefix sum approach. This method is efficient and works well within the provided constraints.

Here's a step-by-step breakdown of the approach:

1. **Prefix Sum Calculation**: We will maintain a running sum of tickets sold up to each stop. This allows us to quickly calculate the total tickets sold in any segment of stops.

2. **Using a Dictionary for Count Tracking**: We will use a dictionary to keep track of how many times each prefix sum has occurred. This will help us determine how many valid starting points exist for a given ending point when we are looking for segments that sum to K.

3. **Iterate Through Stops**: As we iterate through each stop, we will:
   - Update the current prefix sum.
   - Check if there exists a prefix sum that, when subtracted from the current prefix sum, equals K. This means we are looking for `current_sum - K` in our dictionary.
   - Update our dictionary with the current prefix sum.

4. **Count Valid Segments**: For each stop, if we find the required prefix sum in our dictionary, we add the count of how many times that prefix sum has occurred to our total count of valid segments.

Here is the complete Python program implementing this logic:

```python
def count_ways(n, K, a):
    from collections import defaultdict

    # Dictionary to store the frequency of prefix sums
    prefix_count = defaultdict(int)
    prefix_count[0] = 1  # To account for the case where the prefix itself equals K
    current_sum = 0
    total_ways = 0

    for tickets in a:
        current_sum += tickets
        
        # We want to find how many times (current_sum - K) has occurred
        target_sum = current_sum - K
        if target_sum in prefix_count:
            total_ways += prefix_count[target_sum]
        
        # Update the count of the current prefix sum
        prefix_count[current_sum] += 1

    return total_ways

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
K = int(data[1])
a = list(map(int, data[2:n+2]))

# Calculate and print the result
result = count_ways(n, K, a)
print(result)
```

### Explanation of the Code:
- We first read the input values and parse them into the appropriate variables.
- The `count_ways` function implements the logic described above using a dictionary to track prefix sums and their counts.
- We initialize the prefix sum count for zero to handle cases where the prefix itself equals K.
- As we iterate through the list of ticket sales, we update the current prefix sum and check for the required condition.
- Finally, we print the total number of valid segments found.

This solution efficiently counts the number of valid segments in O(n) time, making it suitable for the input size constraints.