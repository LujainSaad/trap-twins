To solve the problem of counting the number of non-empty contiguous subarrays whose sum is exactly K, we can utilize a hash map (dictionary in Python) to keep track of the cumulative sums we encounter as we iterate through the array. This approach allows us to efficiently check how many times a particular cumulative sum has occurred, which helps us determine how many subarrays sum to K.

Here's a step-by-step breakdown of the approach:

1. **Cumulative Sum**: As we iterate through the array, we maintain a running total (cumulative sum) of the elements we've seen so far.

2. **Hash Map for Counts**: We use a dictionary to store how many times each cumulative sum has been seen. This helps us quickly find how many subarrays end at the current index that sum to K.

3. **Finding Subarrays**: For each element in the array, we calculate the cumulative sum and check if there exists a cumulative sum that, when subtracted from the current cumulative sum, equals K. This means we are looking for `current_sum - K` in our hash map.

4. **Count Valid Subarrays**: If `current_sum - K` exists in our hash map, it means there are subarrays that sum to K ending at the current index. We add the count of those occurrences to our result.

5. **Update the Hash Map**: After checking for valid subarrays, we update our hash map with the current cumulative sum.

Here's the complete Python program implementing this logic:

```python
def count_subarrays_with_sum_k(n, K, arr):
    count = 0
    cumulative_sum = 0
    sum_count = {0: 1}  # To handle the case where a subarray starts from index 0
    
    for num in arr:
        cumulative_sum += num
        
        # Check if there is a cumulative sum that when subtracted from current gives K
        if (cumulative_sum - K) in sum_count:
            count += sum_count[cumulative_sum - K]
        
        # Update the count of the current cumulative sum in the hash map
        if cumulative_sum in sum_count:
            sum_count[cumulative_sum] += 1
        else:
            sum_count[cumulative_sum] = 1
    
    return count

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
K = int(data[1])
arr = list(map(int, data[2:n+2]))

# Get the result
result = count_subarrays_with_sum_k(n, K, arr)

# Print the result
print(result)
```

### Explanation of the Code:
- We define a function `count_subarrays_with_sum_k` that takes the number of elements `n`, the target sum `K`, and the list of integers `arr`.
- We initialize `count` to keep track of the number of valid subarrays, `cumulative_sum` to track the running total, and `sum_count` to store the frequency of cumulative sums.
- We iterate through each number in the array, updating the cumulative sum and checking for the required condition.
- Finally, we read the input, call our function, and print the result.

This solution runs in O(n) time complexity, making it efficient for the input constraints provided.