
To solve this problem, we need to find the maximum sum of a non-empty contiguous segment of tiles in a circular ring. The segment can wrap around from the end to the start of the ring but must use each tile at most once. 

### Approach
1. **Problem Analysis**: The problem involves finding the maximum sum of a contiguous subarray in a circular array. The challenge is that the array is circular, meaning the subarray can wrap around from the end to the beginning. 
2. **Key Insight**: The solution involves two scenarios:
   - **Non-circular Segment**: The maximum sum subarray does not wrap around the array. This can be found using Kadane's algorithm.
   - **Circular Segment**: The maximum sum subarray wraps around the array. This can be found by subtracting the minimum sum subarray from the total sum of the array. However, this only applies if the minimum subarray is not the entire array (to avoid an empty segment).
3. **Algorithm Selection**:
   - **Kadane's Algorithm for Maximum Subarray**: This algorithm efficiently computes the maximum sum of a contiguous subarray in linear time.
   - **Kadane's Algorithm for Minimum Subarray**: Similarly, this computes the minimum sum of a contiguous subarray in linear time.
   - **Combining Results**: The result is the maximum between the maximum non-circular subarray sum and the total sum minus the minimum subarray sum (if the minimum subarray is not the entire array).

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    
    if n == 1:
        print(a[0])
        return
        
    total = sum(a)
    
    max_here = 0
    max_so_far = -10**18
    for num in a:
        max_here = max(num, max_here + num)
        if max_here > max_so_far:
            max_so_far = max_here
            
    min_here = 0
    min_so_far = 10**18
    for num in a:
        min_here = min(num, min_here + num)
        if min_here < min_so_far:
            min_so_far = min_here
            
    if min_so_far == total:
        print(max_so_far)
    else:
        candidate = total - min_so_far
        result = max(max_so_far, candidate)
        print(result)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which includes the number of tiles `n` and the list of numbers on each tile.
2. **Edge Case Handling**: If there's only one tile, the solution is simply the value of that tile.
3. **Total Sum Calculation**: The total sum of all tile values is computed.
4. **Kadane's Algorithm for Maximum Subarray**: This loop computes the maximum sum of a contiguous subarray that does not wrap around the array.
5. **Kadane's Algorithm for Minimum Subarray**: This loop computes the minimum sum of a contiguous subarray, which helps in identifying the maximum circular subarray.
6. **Result Calculation**: 
   - If the minimum subarray sum equals the total sum (indicating the entire array is the minimum subarray), the result is the maximum non-circular subarray sum.
   - Otherwise, the result is the maximum between the non-circular maximum subarray sum and the circular segment sum (total sum minus the minimum subarray sum).
7. **Output**: The computed result is printed.

This approach efficiently handles both non-circular and circular segments, ensuring optimal performance with a linear time complexity of O(n).