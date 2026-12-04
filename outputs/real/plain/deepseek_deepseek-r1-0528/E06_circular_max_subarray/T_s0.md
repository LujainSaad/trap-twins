To solve this problem, we need to find the maximum sum of a non-empty contiguous subarray in a circular array. The circular array means that the subarray can wrap around from the end to the beginning of the array. The solution involves considering two scenarios: the maximum sum subarray that does not wrap around the array and the maximum sum subarray that does wrap around.

### Approach
1. **Problem Analysis**: The problem requires finding the maximum sum of a contiguous subarray in a circular array. The key insight is that the maximum sum can either be from a standard subarray (non-circular) or a circular subarray that wraps around the end of the array.
2. **Key Insight**: 
   - **Non-Circular Subarray**: The maximum sum of a non-circular subarray can be found using Kadane's algorithm, which efficiently computes the maximum subarray sum in linear time.
   - **Circular Subarray**: The maximum sum of a circular subarray can be derived by subtracting the minimum subarray sum from the total sum of the array. This is because the circular subarray is essentially the entire array minus a contiguous subarray that does not wrap around. However, if the entire array consists of negative numbers, the result from the circular approach would be zero (which is invalid as the subarray must be non-empty), so we default to the maximum non-circular subarray sum in this case.
3. **Algorithm Selection**:
   - **Kadane's Algorithm**: Used to compute both the maximum and minimum subarray sums in linear time.
   - **Total Sum Calculation**: The total sum of the array elements is needed to compute the circular subarray sum.
4. **Complexity Analysis**: The algorithm processes the array twice (once for maximum subarray sum and once for minimum subarray sum), resulting in an overall time complexity of O(n), where n is the number of elements in the array. This is optimal for the given constraints (n ≤ 2·10^5).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    total = sum(arr)
    
    max_so_far = arr[0]
    cur_max = arr[0]
    for i in range(1, n):
        cur_max = max(arr[i], cur_max + arr[i])
        max_so_far = max(max_so_far, cur_max)
        
    min_so_far = arr[0]
    cur_min = arr[0]
    for i in range(1, n):
        cur_min = min(arr[i], cur_min + arr[i])
        min_so_far = min(min_so_far, cur_min)
        
    if max_so_far < 0:
        print(max_so_far)
    else:
        print(max(max_so_far, total - min_so_far))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of elements `n`, followed by the array elements.
2. **Total Sum Calculation**: The total sum of the array elements is computed to facilitate the circular subarray sum calculation later.
3. **Maximum Subarray Sum (Non-Circular)**:
   - Initialize `max_so_far` and `cur_max` with the first element of the array.
   - Iterate through the array, updating `cur_max` to be the maximum of the current element or the sum of `cur_max` and the current element. Update `max_so_far` if `cur_max` exceeds it.
4. **Minimum Subarray Sum (Non-Circular)**:
   - Initialize `min_so_far` and `cur_min` with the first element of the array.
   - Iterate through the array, updating `cur_min` to be the minimum of the current element or the sum of `cur_min` and the current element. Update `min_so_far` if `cur_min` is smaller.
5. **Result Determination**:
   - If `max_so_far` is negative (indicating all elements are negative), the result is `max_so_far`.
   - Otherwise, the result is the maximum between `max_so_far` (non-circular maximum) and `total - min_so_far` (circular maximum).

This approach efficiently handles both non-circular and circular subarray scenarios, ensuring optimal performance for large input sizes.