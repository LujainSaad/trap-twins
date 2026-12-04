To solve this problem, we need to find the maximum sum of any contiguous subarray (a streak of consecutive days) in an array of integers. This is a classic problem that can be efficiently solved using Kadane's algorithm, which processes the array in a single pass, maintaining the maximum subarray sum encountered so far.

### Approach
1. **Problem Analysis**: The problem requires finding the largest sum of any contiguous subarray within a given array of integers. The array can contain both positive and negative integers, and the subarray must consist of at least one element.
2. **Intuition**: Kadane's algorithm is optimal for this problem because it efficiently computes the maximum subarray sum in linear time (O(n)) with constant space (O(1)). The algorithm works by iterating through the array, maintaining the maximum sum of subarrays ending at each position.
3. **Algorithm Selection**: 
   - Initialize two variables: `current_sum` to store the maximum sum of subarrays ending at the current position, and `best_sum` to store the overall maximum sum encountered.
   - For each element in the array, update `current_sum` to be the maximum of the current element itself or the sum of `current_sum` and the current element. This step decides whether to start a new subarray at the current element or extend the previous subarray.
   - Update `best_sum` if `current_sum` exceeds it.
4. **Complexity Analysis**: The algorithm runs in O(n) time, where n is the number of elements in the array, as it processes each element exactly once. The space complexity is O(1) since only a few variables are used.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    current_sum = arr[0]
    best_sum = arr[0]
    for i in range(1, n):
        current_sum = max(arr[i], current_sum + arr[i])
        if current_sum > best_sum:
            best_sum = current_sum
            
    print(best_sum)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The algorithm starts by reading the number of days `n` and the list of profits or losses for each day.
2. **Initial Setup**: `current_sum` is initialized to the first element of the array, representing the maximum sum of subarrays ending at the first position. `best_sum` is also initialized to this value, as it's the only subarray considered so far.
3. **Iteration**: For each subsequent element in the array:
   - `current_sum` is updated to the maximum of the current element alone or the sum of `current_sum` and the current element. This step effectively decides whether to start a new subarray at the current element or extend the previous subarray.
   - `best_sum` is updated if `current_sum` becomes larger than the previous `best_sum`.
4. **Output**: After processing all elements, `best_sum` holds the maximum subarray sum, which is printed as the result.

This approach efficiently computes the solution in linear time, making it suitable for large input sizes as specified in the problem constraints.