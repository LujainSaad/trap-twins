Here's a complete Python program that solves the problem of counting non-empty contiguous subarrays whose sum is exactly K. The program uses a dictionary to keep track of the cumulative sums and their frequencies, allowing for efficient calculation of the number of valid subarrays.

```python
def count_subarrays_with_sum_k(n, K, arr):
    count = 0
    cumulative_sum = 0
    sum_count = {0: 1}  # Initialize with sum 0 having one occurrence

    for num in arr:
        cumulative_sum += num
        
        # Check if (cumulative_sum - K) exists in the sum_count dictionary
        if (cumulative_sum - K) in sum_count:
            count += sum_count[cumulative_sum - K]
        
        # Update the sum_count dictionary with the current cumulative_sum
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

### Explanation:
1. **Input Handling**: The program reads the input directly from standard input, which is suitable for competitive programming.
2. **Cumulative Sum**: It maintains a running total of the cumulative sum of the elements in the array.
3. **Dictionary for Counts**: A dictionary (`sum_count`) is used to store how many times each cumulative sum has been seen. This allows for quick lookups to determine how many times a particular sum has occurred.
4. **Count Calculation**: For each element in the array, it checks if the difference between the current cumulative sum and K exists in the dictionary. If it does, it adds the count of that sum to the total count of valid subarrays.
5. **Output**: Finally, it prints the total count of subarrays that sum to K.

### Complexity:
- **Time Complexity**: O(n), where n is the number of elements in the array, since each element is processed once.
- **Space Complexity**: O(n) in the worst case for the dictionary storing cumulative sums. 

This approach is efficient and works well within the problem's constraints.