To solve this problem, we need to find the maximum possible sum of a non-empty contiguous subarray within a given array of integers. The solution efficiently computes this using Kadane's algorithm, which processes the array in a single pass, making it optimal for large input sizes.

### Approach
1. **Problem Analysis**: The task is to find the contiguous subarray (a sequence of consecutive elements) with the largest sum. The solution must handle both positive and negative integers efficiently.
2. **Intuition**: Kadane's algorithm works by iterating through the array while maintaining two variables:
   - `current_sum` tracks the maximum sum of the subarray ending at the current position.
   - `best_sum` keeps the highest sum encountered during the traversal.
3. **Algorithm Selection**: For each element, `current_sum` is updated to either the current element itself (starting a new subarray) or the sum of the current element and `current_sum` (extending the previous subarray). `best_sum` is updated whenever `current_sum` exceeds it.
4. **Complexity Analysis**: The algorithm runs in O(n) time, where n is the number of elements, as it processes each element exactly once. The space complexity is O(1) since only a few variables are used.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    if n == 0:
        print(0)
        return
        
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
1. **Reading Input**: The first line reads the number of elements `n`, and the second line reads the array elements.
2. **Initialization**: `current_sum` and `best_sum` are initialized to the first element of the array.
3. **Traversal**: For each subsequent element:
   - `current_sum` is updated to the maximum of the current element or the sum of `current_sum` and the current element. This step decides whether to start a new subarray or extend the existing one.
   - `best_sum` is updated if `current_sum` exceeds it.
4. **Output**: After processing all elements, `best_sum` holds the maximum subarray sum, which is printed.

This approach efficiently computes the solution in linear time, making it suitable for large input sizes as specified in the problem constraints.