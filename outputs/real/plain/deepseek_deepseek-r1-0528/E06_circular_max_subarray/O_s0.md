To solve this problem, we need to find the maximum sum of any non-empty contiguous subarray (a stretch of consecutive tiles) in a given array of integers. The solution efficiently computes this using Kadane's algorithm, which processes the array in linear time, making it suitable for large input sizes.

### Approach
1. **Problem Analysis**: The problem requires finding the maximum sum of any contiguous subarray within a given array. The challenge is to compute this efficiently, especially given the constraints where the array can have up to 200,000 elements.
2. **Kadane's Algorithm**: This algorithm is optimal for solving the maximum subarray sum problem in O(n) time. It works by iterating through the array while maintaining two variables:
   - `max_current`: Tracks the maximum sum of the subarray ending at the current position.
   - `max_global`: Tracks the overall maximum sum encountered during the iteration.
3. **Initialization**: Start with both `max_current` and `max_global` set to the first element of the array.
4. **Iteration**: For each subsequent element, update `max_current` to be the maximum of the current element itself or the sum of `max_current` and the current element. Then, update `max_global` if `max_current` exceeds it.
5. **Edge Handling**: If the array contains only negative numbers, the solution will correctly identify the least negative (or the single largest element) as the maximum sum.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    if n == 0:
        print(0)
        return
        
    max_current = arr[0]
    max_global = arr[0]
    
    for i in range(1, n):
        max_current = max(arr[i], max_current + arr[i])
        if max_current > max_global:
            max_global = max_current
            
    print(max_global)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line reads the number of elements `n`, and the second line reads the array elements.
2. **Initial Check**: If the array is empty (though constraints ensure `n ≥ 1`), it prints 0.
3. **Initialization**: `max_current` and `max_global` are initialized to the first element of the array.
4. **Iterating Through Array**: For each subsequent element:
   - **Update `max_current`**: It is set to the maximum of the current element or the sum of `max_current` and the current element. This step determines whether starting a new subarray at the current element is better than extending the previous subarray.
   - **Update `max_global`**: If `max_current` exceeds `max_global`, `max_global` is updated to this new value.
5. **Output Result**: After processing all elements, `max_global` holds the maximum subarray sum, which is printed.

This approach efficiently computes the solution in O(n) time with O(1) additional space, making it optimal for large input sizes.