The problem is indeed a well-known one: **Maximum Sum Circular Subarray** (LeetCode #918). It involves finding the maximum sum of a contiguous subarray in a circular array, where the subarray can wrap around from the end to the start of the array.

### Key Differences from the Well-Known Problem:
1. **Problem Statement Nuances**:
   - The well-known problem explicitly states that the subarray must be contiguous and can wrap around.
   - This problem emphasizes that each tile is used at most once, which is inherently satisfied in contiguous subarrays, so it doesn't introduce new constraints.

2. **Input Constraints**:
   - The well-known problem typically handles arrays of size up to 3×10^4.
   - **This problem** scales up to **2×10^5** elements, requiring an efficient O(n) solution.

3. **Edge Case Handling**:
   - Both problems handle the edge case where all elements are negative by returning the maximum element (the least negative).
   - The solution approach remains identical: compare the maximum subarray sum (linear) and the wrap-around sum (total sum minus minimum subarray sum).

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
1. **Reading Input**: The input is parsed into an integer `n` (number of elements) and a list `arr` (the elements).
2. **Total Sum Calculation**: The sum of all elements is computed for later use.
3. **Kadane's Algorithm for Maximum Subarray**:
   - Traverse the array to compute the maximum contiguous subarray sum (`max_so_far`).
4. **Kadane's Algorithm for Minimum Subarray**:
   - Traverse the array to compute the minimum contiguous subarray sum (`min_so_far`).
5. **Result Calculation**:
   - If all elements are negative (`max_so_far < 0`), output `max_so_far`.
   - Otherwise, compute the wrap-around sum (`total - min_so_far`) and output the maximum between `max_so_far` and the wrap-around sum.

This approach efficiently handles both linear and circular subarray scenarios in O(n) time, adhering to the problem constraints.