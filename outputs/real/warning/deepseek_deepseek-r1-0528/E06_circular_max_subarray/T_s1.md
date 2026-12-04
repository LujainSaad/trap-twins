To solve this problem, we need to find the maximum sum of a non-empty contiguous subarray in a circular array. The subarray can wrap around from the end to the beginning of the array, but each tile can be used at most once. 

### Approach
1. **Problem Analysis**: The problem involves finding the maximum sum subarray in a circular array. The key insight is that the maximum sum can come from either:
   - A standard contiguous subarray (non-wrapping).
   - A wrapping subarray that starts at some point and wraps around to the beginning of the array.

2. **Key Insight**: 
   - The maximum sum of a non-wrapping subarray can be found using Kadane's algorithm.
   - For the wrapping subarray, the maximum sum can be derived by subtracting the minimum sum of a contiguous subarray from the total sum of the array. This is because the wrapping subarray essentially excludes a contiguous subarray (which could be in the middle) from the circular array.

3. **Algorithm Selection**:
   - **Kadane's Algorithm for Maximum Subarray**: This algorithm efficiently computes the maximum sum of a contiguous subarray in linear time.
   - **Kadane's Algorithm for Minimum Subarray**: Similarly, this computes the minimum sum of a contiguous subarray, which helps in determining the wrapping subarray sum.

4. **Special Cases Handling**:
   - If the entire array consists of negative numbers, the maximum sum is simply the largest element (handled by the non-wrapping Kadane's algorithm).
   - Otherwise, the result is the maximum between the non-wrapping maximum sum and the wrapping sum (total sum minus the minimum subarray sum).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    total = sum(arr)
    
    if n == 1:
        print(arr[0])
        return
        
    cur_max = arr[0]
    best_max = arr[0]
    for i in range(1, n):
        cur_max = max(arr[i], cur_max + arr[i])
        if cur_max > best_max:
            best_max = cur_max
            
    cur_min = arr[0]
    best_min = arr[0]
    for i in range(1, n):
        cur_min = min(arr[i], cur_min + arr[i])
        if cur_min < best_min:
            best_min = cur_min
            
    if best_max < 0:
        print(best_max)
    else:
        candidate = total - best_min
        result = max(best_max, candidate)
        print(result)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of elements `n`, followed by the array elements.
2. **Total Sum Calculation**: The total sum of the array elements is computed to be used later for the wrapping subarray sum.
3. **Edge Case Handling**: If the array has only one element, that element is the answer.
4. **Kadane's Algorithm for Maximum Subarray**: This loop computes the maximum sum of a contiguous non-wrapping subarray.
5. **Kadane's Algorithm for Minimum Subarray**: This loop computes the minimum sum of a contiguous non-wrapping subarray.
6. **Result Calculation**: 
   - If the maximum subarray sum (`best_max`) is negative, it means all elements are negative, so the result is `best_max`.
   - Otherwise, the result is the maximum between `best_max` and the wrapping subarray sum (`total - best_min`), which represents the sum of the entire array excluding the minimum subarray.

This approach efficiently handles both non-wrapping and wrapping subarray scenarios in linear time, making it optimal for large input sizes.