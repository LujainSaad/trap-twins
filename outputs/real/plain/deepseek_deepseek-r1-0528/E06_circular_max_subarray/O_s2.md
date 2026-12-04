To solve this problem, we need to find the maximum sum of any non-empty contiguous subarray within a given array of integers. This is a classic problem known as the maximum subarray sum problem, and it can be efficiently solved using Kadane's algorithm.

### Approach
1. **Problem Analysis**: The task involves processing an array of integers (which can include negative numbers) to determine the contiguous subarray with the largest sum. The solution must handle large input sizes efficiently (up to 200,000 elements).
2. **Kadane's Algorithm**: This algorithm efficiently computes the maximum subarray sum in linear time (O(n)) by traversing the array once. The algorithm maintains two variables:
   - `current_sum`: Tracks the maximum sum of the subarray ending at the current position.
   - `best_sum`: Keeps the overall maximum sum encountered during the traversal.
3. **Initialization**: Start by setting both `current_sum` and `best_sum` to the value of the first element in the array.
4. **Traversal**: For each subsequent element in the array:
   - Update `current_sum` to be the maximum of the current element itself or the sum of `current_sum` and the current element.
   - Update `best_sum` to be the maximum of `best_sum` and the updated `current_sum`.
5. **Output**: After processing all elements, `best_sum` holds the maximum subarray sum, which is printed as the result.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    
    if n == 0:
        print(0)
        return
        
    current_sum = a[0]
    best_sum = a[0]
    
    for i in range(1, n):
        current_sum = max(a[i], current_sum + a[i])
        if current_sum > best_sum:
            best_sum = current_sum
            
    print(best_sum)

if __name__ == "__main__":
    main()
```

### Explanation
- **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of elements `n`, followed by the array elements.
- **Initial Checks**: If the array is empty (though constraints ensure `n ≥ 1`), a fallback prints `0`.
- **Initialization**: Both `current_sum` and `best_sum` are initialized to the first element of the array.
- **Traversal Loop**: For each subsequent element:
  - `current_sum` is updated to either the current element (starting a new subarray) or the sum of `current_sum` and the current element (extending the previous subarray).
  - `best_sum` is updated if `current_sum` exceeds it.
- **Output**: The final value of `best_sum` is printed, representing the maximum subarray sum.

This approach efficiently handles the problem by leveraging Kadane's algorithm, ensuring optimal performance even for large input sizes.