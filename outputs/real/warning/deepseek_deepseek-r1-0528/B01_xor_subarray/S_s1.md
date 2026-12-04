To solve this problem, we need to find the maximum sum of a contiguous subarray (a streak of consecutive days) in an array of integers (daily profits). The solution should efficiently compute this maximum sum even for large input sizes.

### Approach
The problem is a classic example of finding the maximum subarray sum, which can be efficiently solved using Kadane's algorithm. The algorithm works by iterating through the array while maintaining two variables:
1. **current_sum**: This variable keeps track of the maximum sum of the subarray ending at the current position.
2. **best_sum**: This variable stores the maximum sum encountered so far during the traversal.

The steps of the algorithm are as follows:
1. Initialize `current_sum` and `best_sum` to the value of the first element in the array.
2. Iterate through the array starting from the second element:
   - For each element, update `current_sum` to be the maximum of the current element itself or the sum of `current_sum` and the current element. This step effectively decides whether to start a new subarray at the current element or extend the existing subarray.
   - Update `best_sum` to be the maximum of its current value or the updated `current_sum`.
3. After processing all elements, `best_sum` will contain the maximum subarray sum.

This approach efficiently handles both positive and negative values in the array and ensures that the solution is found in linear time, O(n), which is optimal for the given constraints.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    if n == 0:
        print(0)
        return
        
    current = arr[0]
    best = arr[0]
    
    for i in range(1, n):
        current = max(arr[i], current + arr[i])
        best = max(best, current)
        
    print(best)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The algorithm starts by reading the number of days `n` and the list of daily profits.
2. **Edge Case Handling**: If there are no days (`n == 0`), it prints `0` and exits.
3. **Initial Setup**: The `current` and `best` variables are initialized to the value of the first element in the array.
4. **Iteration**: For each subsequent element in the array:
   - **Update Current Sum**: The `current` variable is updated to the maximum of the current element or the sum of the current element and the previous `current` value. This step determines whether to start a new subarray at the current element or extend the previous subarray.
   - **Update Best Sum**: The `best` variable is updated to the maximum of its current value or the new `current` value.
5. **Output**: After processing all elements, the `best` value, which holds the maximum subarray sum, is printed.

This approach efficiently computes the solution in linear time, making it suitable for large input sizes as specified in the problem constraints.