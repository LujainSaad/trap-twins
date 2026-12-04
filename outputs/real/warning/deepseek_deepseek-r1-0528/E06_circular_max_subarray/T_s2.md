To solve this problem, we need to find the maximum sum of a non-empty contiguous subarray in a circular array. The subarray can either be entirely within the array without wrapping around, or it can wrap around from the end of the array to the beginning. 

### Approach
1. **Problem Analysis**: The challenge is to compute the maximum subarray sum in a circular array. The solution involves considering two scenarios:
   - **Non-wrapping subarray**: The maximum sum is derived from a contiguous subarray within the array without wrapping around. This can be found using Kadane's algorithm.
   - **Wrapping subarray**: The maximum sum is derived from a subarray that wraps around from the end to the start of the array. This can be computed by subtracting the minimum contiguous subarray sum from the total sum of the array. 

2. **Key Insight**: 
   - For the non-wrapping case, we apply Kadane's algorithm to find the maximum subarray sum.
   - For the wrapping case, we compute the total sum of the array minus the minimum subarray sum. However, if the entire array consists of negative numbers, the wrapping case (which would result in zero) is invalid, so we only consider the non-wrapping case.

3. **Algorithm Selection**:
   - **Kadane's Algorithm**: Used to compute both the maximum subarray sum (for non-wrapping) and the minimum subarray sum (for wrapping). 
   - **Handling All-Negative Arrays**: If the maximum subarray sum is negative, it indicates all elements are negative, so we directly return the maximum subarray sum (the least negative element).

4. **Complexity Analysis**: The algorithm processes the array twice (once for maximum and once for minimum subarray sums), resulting in a time complexity of O(n), which is optimal for the given constraints (n ≤ 2·10^5).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    
    if n == 0:
        print(0)
        return
        
    total = sum(a)
    
    max_so_far = a[0]
    cur_max = a[0]
    for i in range(1, n):
        cur_max = max(a[i], cur_max + a[i])
        max_so_far = max(max_so_far, cur_max)
    
    min_so_far = a[0]
    cur_min = a[0]
    for i in range(1, n):
        cur_min = min(a[i], cur_min + a[i])
        min_so_far = min(min_so_far, cur_min)
    
    if max_so_far < 0:
        print(max_so_far)
    else:
        candidate2 = total - min_so_far
        print(max(max_so_far, candidate2))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of elements `n`, followed by the array elements.
2. **Edge Case Handling**: If the array is empty, the output is `0`.
3. **Total Sum Calculation**: The total sum of the array elements is computed for later use in the wrapping case.
4. **Kadane's Algorithm for Maximum Subarray Sum**: 
   - Initialize `max_so_far` and `cur_max` to the first element.
   - Iterate through the array, updating `cur_max` to either the current element or the sum of `cur_max` and the current element (whichever is larger). Update `max_so_far` if `cur_max` exceeds it.
5. **Kadane's Algorithm for Minimum Subarray Sum**:
   - Initialize `min_so_far` and `cur_min` to the first element.
   - Iterate through the array, updating `cur_min` to either the current element or the sum of `cur_min` and the current element (whichever is smaller). Update `min_so_far` if `cur_min` is smaller.
6. **Result Determination**:
   - If `max_so_far` is negative (indicating all elements are negative), output `max_so_far`.
   - Otherwise, compute the wrapping case candidate as `total - min_so_far` and output the maximum of `max_so_far` and this candidate.

This approach efficiently handles both non-wrapping and wrapping subarray scenarios, ensuring optimal performance for large input sizes.