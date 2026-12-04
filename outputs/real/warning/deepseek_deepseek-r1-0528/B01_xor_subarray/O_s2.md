To solve this problem, we need to find the maximum possible sum of a non-empty contiguous subarray within a given array of integers. The solution efficiently computes this using Kadane's algorithm, which processes each element in the array exactly once, making it optimal for large input sizes.

### Approach
1. **Problem Analysis**: The task involves identifying the contiguous subarray (a segment of consecutive elements) with the highest sum. The challenge is to compute this efficiently given the constraints (n up to 200,000 and values ranging from -10^9 to 10^9).
2. **Kadane's Algorithm**: This algorithm is chosen for its O(n) time complexity, which is optimal for the problem constraints. The algorithm works by traversing the array while maintaining two variables:
   - **current_sum**: Tracks the maximum sum of the subarray ending at the current position.
   - **best_sum**: Stores the maximum sum encountered during the traversal.
3. **Key Insight**: For each element, the algorithm decides whether to start a new subarray at the current element or extend the previous subarray. This decision is based on which option yields a higher sum.
4. **Edge Handling**: The algorithm naturally handles edge cases such as all negative numbers by ensuring the best_sum is at least the largest single element in the array.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the array size `n`, followed by the array elements.
2. **Initialization**: `current_sum` is initialized to the first element of the array, as the maximum subarray ending at the first element is the element itself. Similarly, `best_sum` starts as the first element.
3. **Traversal**: For each subsequent element, `current_sum` is updated to be the maximum of the current element itself or the sum of the current element and the previous `current_sum`. This step effectively decides whether to start a new subarray or extend the existing one.
4. **Updating Best Sum**: After updating `current_sum`, it is compared with `best_sum`. If it exceeds `best_sum`, `best_sum` is updated.
5. **Output**: After processing all elements, `best_sum` holds the maximum subarray sum, which is printed as the result.

This approach efficiently computes the solution in linear time, making it suitable for large input sizes as specified in the problem constraints.