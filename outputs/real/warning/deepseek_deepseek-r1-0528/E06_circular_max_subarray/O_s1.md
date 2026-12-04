To solve this problem, we need to find the maximum sum of any non-empty contiguous subarray within a given array of integers. This is a classic problem in computer science known as the maximum subarray problem, and it can be efficiently solved using Kadane's algorithm.

### Approach
1. **Problem Analysis**: The task is to find a contiguous subarray (a sequence of consecutive elements) that has the largest sum. The solution must handle arrays of varying sizes, including those with all negative numbers, where the result would be the least negative (or the single smallest negative) number in the array.
2. **Kadane's Algorithm**: This algorithm efficiently computes the maximum subarray sum in linear time by iterating through the array once. The key idea is to maintain two variables:
   - `current_sum`: Tracks the maximum sum of the subarray ending at the current position.
   - `max_sum`: Tracks the overall maximum sum encountered so far.
3. **Initialization**: Start by initializing `current_sum` and `max_sum` to the value of the first element in the array.
4. **Iteration**: For each subsequent element, update `current_sum` to be the maximum of the current element itself or the sum of `current_sum` and the current element. Then, update `max_sum` if `current_sum` exceeds it.
5. **Output**: After processing all elements, `max_sum` holds the solution.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    if n == 0:
        print(0)
        return
        
    current_sum = arr[0]
    max_sum = arr[0]
    
    for i in range(1, n):
        current_sum = max(arr[i], current_sum + arr[i])
        if current_sum > max_sum:
            max_sum = current_sum
            
    print(max_sum)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line reads the number of elements `n`, and the second line reads the array elements.
2. **Edge Handling**: If `n` is zero (though constraints ensure `n ≥ 1`), it prints `0` and exits.
3. **Initialization**: `current_sum` and `max_sum` are initialized to the first element of the array.
4. **Iterating Through Array**: For each subsequent element:
   - **Update `current_sum`**: It is set to the maximum of the current element or the sum of `current_sum` and the current element. This step decides whether to start a new subarray at the current element or extend the existing subarray.
   - **Update `max_sum`**: If `current_sum` exceeds `max_sum`, `max_sum` is updated to `current_sum`.
5. **Output Result**: After processing all elements, `max_sum` contains the maximum subarray sum, which is printed.

This approach efficiently computes the solution in O(n) time with O(1) additional space, making it optimal for large input sizes as specified in the problem constraints.