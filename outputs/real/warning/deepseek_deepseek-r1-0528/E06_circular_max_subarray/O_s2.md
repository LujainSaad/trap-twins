To solve this problem, we need to find the maximum sum of any non-empty contiguous subarray (a stretch of consecutive tiles) in a given array of integers. The solution efficiently computes this using Kadane's algorithm, which processes the array in a single pass, making it optimal for large input sizes.

### Approach
1. **Problem Analysis**: The problem requires finding the maximum sum of any contiguous subarray within a given array. The constraints specify that the array can be very large (up to 200,000 elements), necessitating an efficient O(n) solution.
2. **Kadane's Algorithm**: This algorithm is chosen for its efficiency and simplicity. It works by iterating through the array while maintaining two variables:
   - `current_sum`: Tracks the maximum sum of the subarray ending at the current position.
   - `best_sum`: Tracks the overall maximum sum encountered so far.
3. **Key Insight**: For each element in the array, the algorithm decides whether to start a new subarray at the current element or extend the existing subarray. This decision is based on which option yields a higher sum.
4. **Edge Handling**: The algorithm naturally handles edge cases such as all negative numbers by ensuring that the maximum sum is at least the largest single element (since the subarray must be non-empty).

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    current = arr[0]
    best = arr[0]
    for i in range(1, n):
        current = max(arr[i], current + arr[i])
        if current > best:
            best = current
            
    print(best)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The algorithm starts by reading the input values: the number of elements `n` and the array `arr`.
2. **Initial Setup**: The variables `current` and `best` are initialized to the first element of the array. These will track the maximum subarray sum ending at the current position and the overall maximum sum, respectively.
3. **Iteration**: The algorithm iterates through the array starting from the second element. For each element:
   - `current` is updated to the maximum of the current element itself or the sum of the current element and the previous `current` value. This step effectively decides whether to start a new subarray or extend the previous one.
   - `best` is updated if the new `current` value exceeds the previous `best` value.
4. **Output**: After processing all elements, the value of `best` is printed, representing the maximum subarray sum.

This approach efficiently computes the solution in linear time, O(n), with constant space complexity, O(1), making it suitable for large input sizes as specified in the problem constraints.