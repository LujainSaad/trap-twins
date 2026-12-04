To solve this problem, we need to find the maximum possible sum of a non-empty contiguous subarray within a given array of integers. This is a classic problem that can be efficiently solved using Kadane's algorithm, which processes the array in a single pass, making it optimal for large input sizes.

### Approach
1. **Problem Analysis**: The task is to find the maximum sum of any contiguous subarray in the given array. The solution must handle both positive and negative integers efficiently.
2. **Kadane's Algorithm**: The algorithm works by iterating through each element of the array while maintaining two variables:
   - `current_sum`: Tracks the maximum sum of the subarray ending at the current position.
   - `best_sum`: Tracks the overall maximum sum encountered during the traversal.
3. **Key Insight**: For each element, the algorithm decides whether to start a new subarray at the current element or extend the previous subarray. This decision is based on which option yields a higher sum.
4. **Initialization**: Initialize `current_sum` and `best_sum` to the first element of the array.
5. **Iteration**: For each subsequent element, update `current_sum` to be the maximum of the current element itself or the sum of `current_sum` and the current element. Then, update `best_sum` if `current_sum` exceeds it.
6. **Output**: After processing all elements, `best_sum` holds the maximum subarray sum.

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
        num = arr[i]
        current_sum = max(num, current_sum + num)
        best_sum = max(best_sum, current_sum)
        
    print(best_sum)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the array size `n`, followed by the array elements.
2. **Initialization**: Both `current_sum` and `best_sum` are initialized to the first element of the array. This handles the base case where the array has only one element.
3. **Traversal**: The loop starts from the second element. For each element:
   - `current_sum` is updated to either start a new subarray at the current element or extend the previous subarray (whichever gives a higher sum).
   - `best_sum` is updated to the maximum of its current value or the new `current_sum`.
4. **Output**: After processing all elements, the value of `best_sum` is printed, representing the maximum sum of any contiguous subarray.

This approach efficiently computes the solution in O(n) time with O(1) additional space, making it suitable for large input sizes as specified in the problem constraints.