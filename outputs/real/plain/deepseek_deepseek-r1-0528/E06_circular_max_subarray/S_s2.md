To solve this problem, we need to find the maximum sum of any contiguous subarray within a given array of integers. This is a classic problem known as the maximum subarray problem, and it can be efficiently solved using Kadane's algorithm. The algorithm processes the array in a single pass, maintaining the maximum subarray sum encountered so far.

### Approach
1. **Problem Analysis**: The problem requires finding a contiguous subarray (a sequence of consecutive elements) such that the sum of its elements is maximized. The array can contain both positive and negative integers, and the subarray must be non-empty.
2. **Intuition**: Kadane's algorithm works by iterating through the array and for each element, it decides whether to start a new subarray at the current element or extend the previous subarray. The decision is based on which option yields a higher sum: the current element alone or the current element added to the sum of the previous subarray.
3. **Algorithm Selection**: Kadane's algorithm is chosen for its efficiency, as it processes the array in O(n) time with O(1) space complexity, making it suitable for large input sizes (up to 200,000 elements).
4. **Optimization**: The algorithm initializes two variables, `current_sum` and `best_sum`, both set to the value of the first element. As it iterates through the array, `current_sum` is updated to either the current element or the sum of the current element and the previous `current_sum`, whichever is larger. `best_sum` keeps track of the highest sum encountered during the iteration.
5. **Complexity Analysis**: The algorithm runs in linear time, O(n), where n is the number of elements in the array. This is optimal for the given constraints.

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
1. **Initialization**: The first element of the array is used to initialize both `current_sum` and `best_sum`. This handles the base case where the array has only one element.
2. **Iteration**: For each subsequent element in the array:
   - **Update `current_sum`**: The algorithm decides whether to start a new subarray at the current element or extend the previous subarray. This is done by comparing the current element with the sum of the current element and the previous `current_sum`.
   - **Update `best_sum`**: The maximum of the current `best_sum` and the updated `current_sum` is stored in `best_sum` to keep track of the highest sum encountered.
3. **Output**: After processing all elements, `best_sum` holds the maximum subarray sum, which is printed as the result.

This approach efficiently computes the solution in linear time, making it optimal for large input sizes while ensuring correctness for all possible cases, including arrays with all negative numbers.