To solve the problem of counting the number of non-empty contiguous subarrays whose sum is exactly K, we can use a hash map (dictionary in Python) to keep track of the cumulative sums we've encountered so far. This approach allows us to efficiently determine how many times we've seen a cumulative sum that, when subtracted from the current cumulative sum, equals K.

Here's a step-by-step breakdown of the approach:

1. **Cumulative Sum**: As we iterate through the array, we maintain a cumulative sum of the elements we've seen so far.

2. **Hash Map**: We use a dictionary to store how many times each cumulative sum has been seen. This will help us quickly find how many times we've encountered a sum that would lead to a subarray summing to K.

3. **Count Subarrays**: For each element in the array, we check if the cumulative sum minus K exists in our hash map. If it does, it means there are subarrays that sum to K ending at the current index.

4. **Update Hash Map**: After checking, we update our hash map with the current cumulative sum.

5. **Edge Cases**: We also need to handle the case where the cumulative sum itself equals K, which can be done by initializing our hash map with the cumulative sum of 0 set to 1.

Here is the complete Python program implementing this logic:

```python
def count_subarrays_with_sum_k(n, K, arr):
    cumulative_sum = 0
    count = 0
    sum_count = {0: 1}  # Initialize with sum 0 seen once

    for num in arr:
        cumulative_sum += num
        
        # Check if (cumulative_sum - K) exists in the map
        if (cumulative_sum - K) in sum_count:
            count += sum_count[cumulative_sum - K]
        
        # Update the count of the current cumulative sum
        if cumulative_sum in sum_count:
            sum_count[cumulative_sum] += 1
        else:
            sum_count[cumulative_sum] = 1

    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:n+2]))
    
    result = count_subarrays_with_sum_k(n, K, arr)
    print(result)
```

### Explanation of the Code:
- We define a function `count_subarrays_with_sum_k` that takes the number of elements `n`, the target sum `K`, and the list of integers `arr`.
- We initialize `cumulative_sum` to keep track of the running total and `count` to count the valid subarrays.
- We use a dictionary `sum_count` to store how many times each cumulative sum has been seen, starting with `{0: 1}` to account for any subarray that sums to K from the beginning.
- We iterate through each number in the array, updating the cumulative sum and checking if the required previous sum exists in our dictionary.
- Finally, we read input, call our function, and print the result.

This solution is efficient with a time complexity of O(n) and space complexity of O(n) due to the hash map, making it suitable for the input constraints.