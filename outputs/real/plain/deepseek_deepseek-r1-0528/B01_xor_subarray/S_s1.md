To solve this problem, we need to find the maximum sum of any contiguous subarray (streak of consecutive days) in an array of integers (profits). This is a classic problem that can be efficiently solved using Kadane's algorithm, which processes the array in a single pass, maintaining the maximum subarray sum encountered so far.

### Approach
1. **Problem Analysis**: The problem requires finding the largest sum of any contiguous subarray within a given array of integers. The array can contain both positive and negative integers, and the subarray must consist of at least one element.
2. **Intuition**: Kadane's algorithm works by iterating through the array and for each element, it decides whether to start a new subarray at the current element or extend the existing subarray. The key insight is that if the current element is greater than the sum of the existing subarray plus the current element, it's better to start a new subarray from the current element.
3. **Algorithm Selection**: We use Kadane's algorithm because it efficiently computes the maximum subarray sum in O(n) time with O(1) space complexity, which is optimal for the given constraints (n ≤ 2·10^5).
4. **Complexity Analysis**: The algorithm processes each element exactly once, leading to a time complexity of O(n). The space complexity is O(1) as we only use a few variables to store intermediate results.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    current_sum = best_sum = arr[0]
    for i in range(1, n):
        current_sum = max(arr[i], current_sum + arr[i])
        best_sum = max(best_sum, current_sum)
        
    print(best_sum)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We start by reading the number of days `n` and the list of profits `arr`.
2. **Tracking Variables**: We initialize two variables, `current_sum` and `best_sum`, both set to the first element of the array. `current_sum` keeps track of the maximum subarray sum ending at the current position, while `best_sum` stores the overall maximum subarray sum encountered so far.
3. **Iteration**: For each subsequent element in the array:
   - **Update `current_sum`**: The value of `current_sum` is updated to be the maximum of the current element itself or the sum of the current element and the previous `current_sum`. This step decides whether to start a new subarray at the current element or extend the existing subarray.
   - **Update `best_sum`**: If the updated `current_sum` is greater than `best_sum`, we update `best_sum` to this new value.
4. **Output**: After processing all elements, `best_sum` holds the maximum subarray sum, which is printed as the result.

This approach efficiently computes the solution in linear time, making it suitable for large input sizes as specified in the problem constraints.