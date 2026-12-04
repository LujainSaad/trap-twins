To solve this problem, we need to find the maximum sum of a non-empty contiguous subarray in a circular array. The subarray can wrap around from the end of the array to the beginning, but each tile can be used at most once. 

### Approach
1. **Problem Analysis**: The problem involves finding the maximum sum subarray in a circular array. The solution must consider both contiguous subarrays within the linear array and subarrays that wrap around from the end to the beginning of the array.
2. **Key Insight**: The maximum sum can be either:
   - The maximum subarray sum in the linear array (using Kadane's algorithm).
   - The total sum of the array minus the minimum subarray sum (which represents the sum of the subarray that, when excluded, leaves a contiguous wrap-around segment with the maximum sum).
3. **Algorithm Selection**:
   - **Kadane's Algorithm for Maximum Subarray**: This algorithm efficiently finds the maximum sum of a contiguous subarray in a linear array.
   - **Kadane's Algorithm for Minimum Subarray**: This helps in finding the minimum contiguous subarray sum, which, when subtracted from the total sum of the array, gives the maximum sum of the wrap-around segment.
4. **Edge Handling**: If all elements in the array are negative, the maximum sum is simply the largest element (handled by the linear Kadane's algorithm), as the wrap-around sum would be zero (which is invalid for a non-empty subarray).

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    total = sum(arr)
    
    max_ending_here = arr[0]
    max_so_far = arr[0]
    for i in range(1, n):
        max_ending_here = max(arr[i], max_ending_here + arr[i])
        max_so_far = max(max_so_far, max_ending_here)
        
    min_ending_here = arr[0]
    min_so_far = arr[0]
    for i in range(1, n):
        min_ending_here = min(arr[i], min_ending_here + arr[i])
        min_so_far = min(min_so_far, min_ending_here)
        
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
2. **Total Sum Calculation**: The total sum of the array elements is computed to be used later for the wrap-around sum calculation.
3. **Kadane's Algorithm for Maximum Subarray**: This algorithm iterates through the array to find the maximum sum of any contiguous subarray without considering the circular nature.
4. **Kadane's Algorithm for Minimum Subarray**: This algorithm finds the minimum sum of any contiguous subarray, which helps in determining the maximum wrap-around sum when subtracted from the total sum.
5. **Result Calculation**: 
   - If the maximum subarray sum from the linear pass is negative, it means all elements are negative, so the result is the largest (least negative) element.
   - Otherwise, the result is the maximum between the linear maximum subarray sum and the wrap-around sum (total sum minus the minimum subarray sum).

This approach efficiently handles both linear and circular subarray scenarios, ensuring optimal performance with a time complexity of O(n).