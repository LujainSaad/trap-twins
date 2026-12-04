To solve this problem, we need to find the maximum sum of a non-empty contiguous subarray within a given array of integers. The solution efficiently handles this using Kadane's algorithm, which processes the array in a single pass, making it optimal for large input sizes.

### Approach
1. **Problem Analysis**: The task is to find the contiguous subarray (a sequence of consecutive elements) with the largest sum. The subarray must be non-empty, meaning it should contain at least one element.
2. **Intuition**: Kadane's algorithm is well-suited for this problem because it efficiently computes the maximum subarray sum by dynamically tracking the best possible sum ending at each position in the array. This approach ensures that we only need to traverse the array once.
3. **Algorithm Selection**: 
   - **Initialization**: Start by setting both the current sum and the best sum to the value of the first element in the array.
   - **Iteration**: For each subsequent element, update the current sum to be the maximum of the current element itself or the sum of the current element and the previous current sum. This step decides whether to start a new subarray at the current element or extend the previous subarray.
   - **Update Best Sum**: After updating the current sum, compare it with the best sum encountered so far and update the best sum if the current sum is greater.
4. **Complexity Analysis**: The algorithm runs in O(n) time, where n is the number of elements in the array, as it processes each element exactly once. The space complexity is O(1) since only a few variables are used for tracking sums.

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
- **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of elements, and the subsequent values form the array.
- **Initialization**: The initial values for `current_sum` and `best_sum` are set to the first element of the array. This handles the base case where the array has only one element.
- **Iteration**: For each subsequent element, the algorithm checks whether starting a new subarray at the current element yields a higher sum than extending the existing subarray. This decision is made using the `max` function.
- **Tracking Best Sum**: The best sum encountered during the iteration is updated whenever the current sum exceeds it.
- **Output**: After processing all elements, the best sum, representing the maximum subarray sum, is printed.

This approach efficiently computes the solution in linear time, making it suitable for large input sizes as specified in the problem constraints.