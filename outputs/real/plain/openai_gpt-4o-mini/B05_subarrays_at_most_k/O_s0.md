Here's a complete Python program that solves the problem of counting the number of non-empty contiguous subarrays whose sum is exactly K. The program uses a hashmap to efficiently track the cumulative sums and their frequencies, allowing us to determine how many subarrays sum to K in linear time.

```python
def count_subarrays_with_sum_k(n, K, arr):
    count = 0
    cumulative_sum = 0
    sum_frequency = {0: 1}  # To handle the case where a subarray starts from index 0

    for num in arr:
        cumulative_sum += num
        
        # Check if there is a cumulative_sum that when subtracted from current cumulative_sum gives K
        if (cumulative_sum - K) in sum_frequency:
            count += sum_frequency[cumulative_sum - K]
        
        # Update the frequency of the current cumulative_sum
        if cumulative_sum in sum_frequency:
            sum_frequency[cumulative_sum] += 1
        else:
            sum_frequency[cumulative_sum] = 1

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
1. **Function Definition**: The function `count_subarrays_with_sum_k` takes the number of elements `n`, the target sum `K`, and the list of integers `arr`.
2. **Initialization**: 
   - `count` is initialized to 0 to keep track of the number of valid subarrays.
   - `cumulative_sum` is initialized to 0 to store the running total of the elements.
   - `sum_frequency` is a dictionary initialized with `{0: 1}` to handle cases where the cumulative sum itself equals K.
3. **Iterating through the array**: For each number in the array:
   - Update the `cumulative_sum`.
   - Check if `(cumulative_sum - K)` exists in `sum_frequency`. If it does, it means there are subarrays that sum to K, and we add the frequency of that cumulative sum to `count`.
   - Update the frequency of the current `cumulative_sum` in the `sum_frequency` dictionary.
4. **Input Handling**: The program reads input directly from standard input, which is suitable for competitive programming.
5. **Output**: Finally, it prints the result.

### Complexity:
- **Time Complexity**: O(n), where n is the number of elements in the array. Each element is processed once.
- **Space Complexity**: O(n) in the worst case for the hashmap storing cumulative sums. 

This solution is efficient and works well within the given constraints.