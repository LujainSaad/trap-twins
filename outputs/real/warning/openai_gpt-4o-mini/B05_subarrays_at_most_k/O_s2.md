To solve the problem of counting the number of non-empty contiguous subarrays whose sum is exactly K, we can utilize a hashmap (or dictionary in Python) to keep track of the cumulative sums we encounter as we iterate through the array. This approach allows us to efficiently determine how many times a particular sum has occurred, which helps in identifying subarrays that meet the required sum condition.

Here's a step-by-step breakdown of the approach:

1. **Cumulative Sum**: As we iterate through the array, we maintain a cumulative sum of the elements we've seen so far.

2. **HashMap for Counts**: We use a dictionary to store how many times each cumulative sum has been seen. This allows us to quickly check how many times we've encountered a sum that, when subtracted from the current cumulative sum, equals K.

3. **Count Valid Subarrays**: For each element in the array, we calculate the current cumulative sum. We then check if `(current_sum - K)` exists in our hashmap. If it does, it means there are subarrays that sum to K ending at the current index.

4. **Update the HashMap**: After checking, we update our hashmap with the current cumulative sum.

5. **Output the Result**: Finally, we print the total count of valid subarrays.

Here's the complete Python program implementing this logic:

```python
def count_subarrays_with_sum_k(n, K, arr):
    cumulative_sum = 0
    count = 0
    sum_counts = {0: 1}  # Initialize with sum 0 to handle cases where cumulative_sum == K

    for num in arr:
        cumulative_sum += num
        
        # Check if there exists a cumulative sum that would give us the required sum K
        if (cumulative_sum - K) in sum_counts:
            count += sum_counts[cumulative_sum - K]
        
        # Update the count of the current cumulative sum in the hashmap
        if cumulative_sum in sum_counts:
            sum_counts[cumulative_sum] += 1
        else:
            sum_counts[cumulative_sum] = 1

    return count

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
K = int(data[1])
arr = list(map(int, data[2:n+2]))

# Get the result and print it
result = count_subarrays_with_sum_k(n, K, arr)
print(result)
```

### Explanation of the Code:
- We define a function `count_subarrays_with_sum_k` that takes the number of elements `n`, the target sum `K`, and the list of integers `arr`.
- We initialize `cumulative_sum` to keep track of the running total and `count` to store the number of valid subarrays found.
- The dictionary `sum_counts` is initialized with `{0: 1}` to account for cases where the cumulative sum itself equals K.
- We iterate through each number in the array, updating the cumulative sum and checking for the existence of the required previous sum in the hashmap.
- Finally, we read input, call the function, and print the result.

This solution is efficient with a time complexity of O(n) and a space complexity of O(n) due to the hashmap, making it suitable for the input constraints provided.