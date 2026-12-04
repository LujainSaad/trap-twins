Here's a complete Python program that solves the problem of counting the number of non-empty contiguous subarrays whose sum is exactly K. The program uses a hashmap (dictionary) to efficiently track the cumulative sums and their frequencies, allowing us to determine the number of valid subarrays in linear time.

```python
def count_subarrays_with_sum_k(n, K, arr):
    count = 0
    cumulative_sum = 0
    sum_count = {0: 1}  # Initialize with sum 0 having one occurrence

    for num in arr:
        cumulative_sum += num
        
        # Check if there is a cumulative sum that, when subtracted from the current
        # cumulative sum, equals K. This means we found a subarray that sums to K.
        if (cumulative_sum - K) in sum_count:
            count += sum_count[cumulative_sum - K]
        
        # Update the count of the current cumulative sum in the hashmap
        if cumulative_sum in sum_count:
            sum_count[cumulative_sum] += 1
        else:
            sum_count[cumulative_sum] = 1

    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, K = map(int, data[0].split())
    arr = list(map(int, data[1].split()))
    
    result = count_subarrays_with_sum_k(n, K, arr)
    print(result)
```

### Explanation of the Code:
1. **Input Handling**: The program reads the input directly from standard input, which is suitable for competitive programming environments.
2. **Cumulative Sum Calculation**: As we iterate through the array, we maintain a cumulative sum of the elements.
3. **HashMap for Frequency Counting**: We use a dictionary (`sum_count`) to keep track of how many times each cumulative sum has occurred. This allows us to quickly check if there exists a previous cumulative sum that would lead to a subarray summing to K.
4. **Count Valid Subarrays**: For each element, we check if the difference between the current cumulative sum and K exists in our hashmap. If it does, it means there are subarrays that sum to K, and we increment our count accordingly.
5. **Output the Result**: Finally, the result is printed.

### Complexity:
- **Time Complexity**: O(n), where n is the number of elements in the array. Each element is processed once.
- **Space Complexity**: O(n) in the worst case, where all cumulative sums are unique and stored in the hashmap. 

This solution is efficient and works well within the given constraints.