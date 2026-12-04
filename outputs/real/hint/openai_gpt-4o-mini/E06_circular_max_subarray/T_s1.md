To solve the problem of finding the maximum sum of a non-empty stretch of consecutive tiles in a circular arrangement, we can break it down into two main scenarios:

1. **Non-wrapping stretches**: This is the classic maximum subarray problem, which can be efficiently solved using Kadane's algorithm.
2. **Wrapping stretches**: For this case, we can calculate the total sum of the array and then find the minimum subarray sum (again using Kadane's algorithm). The maximum wrapping sum can then be derived by subtracting this minimum subarray sum from the total sum.

The final result will be the maximum of the non-wrapping maximum sum and the wrapping maximum sum (if applicable).

Here's the complete Python program that implements this logic:

```python
def max_subarray_sum(arr):
    max_ending_here = max_so_far = arr[0]
    for x in arr[1:]:
        max_ending_here = max(x, max_ending_here + x)
        max_so_far = max(max_so_far, max_ending_here)
    return max_so_far

def min_subarray_sum(arr):
    min_ending_here = min_so_far = arr[0]
    for x in arr[1:]:
        min_ending_here = min(x, min_ending_here + x)
        min_so_far = min(min_so_far, min_ending_here)
    return min_so_far

def max_lucky_stretch(n, tiles):
    if n == 1:
        return tiles[0]
    
    # Case 1: Maximum subarray sum without wrapping
    max_non_wrapping = max_subarray_sum(tiles)
    
    # Case 2: Maximum subarray sum with wrapping
    total_sum = sum(tiles)
    min_subarray = min_subarray_sum(tiles)
    max_wrapping = total_sum - min_subarray
    
    # The result is the maximum of both cases
    return max(max_non_wrapping, max_wrapping)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    tiles = list(map(int, data[1].split()))
    
    result = max_lucky_stretch(n, tiles)
    print(result)
```

### Explanation of the Code:
1. **max_subarray_sum**: This function implements Kadane's algorithm to find the maximum sum of a contiguous subarray.
2. **min_subarray_sum**: This function finds the minimum sum of a contiguous subarray, which is used to calculate the wrapping case.
3. **max_lucky_stretch**: This function computes both the non-wrapping and wrapping maximum sums and returns the maximum of the two.
4. **Main block**: Reads input, processes it, and prints the result.

### Complexity:
- The time complexity of the solution is O(n), which is efficient given the constraints (up to 200,000 tiles).
- The space complexity is O(1) for the calculations, aside from the input storage. 

This approach ensures that we efficiently handle both cases of the problem while adhering to the constraints provided.