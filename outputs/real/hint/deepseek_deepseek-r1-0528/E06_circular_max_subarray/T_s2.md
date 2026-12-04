To solve this problem, we need to find the maximum sum of a non-empty contiguous subarray in a circular array. The circular nature means that the subarray can wrap around from the end of the array to the beginning. The solution involves considering two scenarios: the maximum sum subarray that does not wrap around (handled by Kadane's algorithm) and the maximum sum subarray that wraps around (handled by subtracting the minimum subarray sum from the total array sum).

### Approach
1. **Problem Analysis**: The problem requires finding the maximum sum of a contiguous subarray in a circular array. The circular array allows the subarray to start at any index and wrap around to the beginning. The solution must efficiently handle large input sizes (up to 200,000 elements).
2. **Key Insight**: The maximum sum can be either:
   - **Non-wrapping subarray**: The standard maximum subarray sum found using Kadane's algorithm.
   - **Wrapping subarray**: The total sum of the array minus the minimum subarray sum. This is because the wrapping subarray can be viewed as the complement of a contiguous subarray in the middle of the array.
3. **Algorithm Selection**:
   - **Kadane's Algorithm for Maximum Subarray**: This algorithm efficiently computes the maximum sum of a contiguous subarray in linear time.
   - **Kadane's Algorithm for Minimum Subarray**: Similarly, this computes the minimum sum of a contiguous subarray, which helps in determining the wrapping subarray sum.
4. **Edge Handling**: If all elements in the array are negative, the maximum sum is simply the largest element (handled by checking if the maximum subarray sum is negative).

### Solution Code
```python
def main():
    n = int(input().strip())
    a = list(map(int, input().split()))
    
    total = sum(a)
    max_here = a[0]
    max_total = a[0]
    min_here = a[0]
    min_total = a[0]
    
    for i in range(1, n):
        max_here = max(a[i], max_here + a[i])
        max_total = max(max_total, max_here)
        
        min_here = min(a[i], min_here + a[i])
        min_total = min(min_total, min_here)
    
    if max_total < 0:
        print(max_total)
    else:
        print(max(max_total, total - min_total))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of the number of elements `n` and the array `a` of integers.
2. **Initialization**: Variables `total` (sum of all elements), `max_here` (current maximum subarray sum), `max_total` (overall maximum subarray sum), `min_here` (current minimum subarray sum), and `min_total` (overall minimum subarray sum) are initialized with the first element of the array.
3. **Iterating Through the Array**:
   - **Maximum Subarray Sum**: For each element, update `max_here` to be the maximum of the current element or the sum of `max_here` and the current element. Update `max_total` if `max_here` exceeds it.
   - **Minimum Subarray Sum**: Similarly, update `min_here` to be the minimum of the current element or the sum of `min_here` and the current element. Update `min_total` if `min_here` is smaller.
4. **Result Calculation**: 
   - If `max_total` is negative (all elements are negative), the result is `max_total`.
   - Otherwise, the result is the maximum of `max_total` (non-wrapping subarray) and `total - min_total` (wrapping subarray).
5. **Output**: The computed maximum sum is printed.

This approach efficiently handles the circular array problem by leveraging Kadane's algorithm for both maximum and minimum subarray sums, ensuring optimal performance for large inputs.