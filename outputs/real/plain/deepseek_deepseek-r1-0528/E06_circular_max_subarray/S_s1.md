To solve this problem, we need to find the maximum sum of any non-empty contiguous subarray (a run of consecutive days) in a given array of integers. This is a classic problem that can be efficiently solved using Kadane's algorithm, which processes the array in a single pass with linear time complexity, making it suitable for large input sizes.

### Approach
1. **Problem Analysis**: The problem requires finding the largest sum of any contiguous subarray within a given array. The constraints specify that the array can have up to 200,000 elements, so an O(n) solution is necessary.
2. **Kadane's Algorithm**: This algorithm works by iterating through the array while maintaining two variables:
   - `current_sum` keeps track of the maximum sum of the subarray ending at the current position.
   - `best_sum` keeps track of the overall maximum sum encountered so far.
3. **Initialization**: Start with `current_sum` and `best_sum` set to the first element of the array.
4. **Iteration**: For each subsequent element, update `current_sum` to be the maximum of the current element itself or the sum of `current_sum` and the current element. Then, update `best_sum` to be the maximum of its previous value or the new `current_sum`.
5. **Output**: After processing all elements, `best_sum` holds the maximum subarray sum, which is printed as the result.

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
1. **Reading Input**: The first line reads the number of days `n`, and the second line reads the array of temperature changes.
2. **Edge Handling**: If `n` is zero (though constraints ensure `n` is at least 1), it prints 0.
3. **Initialization**: `current_sum` and `best_sum` are initialized to the first element of the array.
4. **Processing Elements**: For each subsequent element, `current_sum` is updated to either the current element (starting a new subarray) or the sum of `current_sum` and the current element (extending the existing subarray). `best_sum` is updated whenever `current_sum` exceeds it.
5. **Output**: After processing all elements, `best_sum` contains the maximum subarray sum, which is printed.

This approach efficiently computes the solution in O(n) time with O(1) additional space, making it optimal for large input sizes.