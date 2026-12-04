To solve the problem of finding the maximum sum of a non-empty stretch of consecutive tiles in a circular arrangement, we can break down the solution into two main parts:

1. **Finding the Maximum Subarray Sum in a Linear Array**: We can use Kadane's algorithm to find the maximum sum of a contiguous subarray in a linear array. This will help us find the maximum sum for stretches that do not wrap around.

2. **Handling the Circular Nature of the Array**: To account for stretches that wrap around from the end of the array back to the beginning, we can calculate the total sum of the array and then find the minimum subarray sum using Kadane's algorithm again. The maximum sum of a wrap-around stretch can then be computed as the total sum minus the minimum subarray sum.

3. **Combining Results**: The final result will be the maximum of the two values obtained: the maximum sum from the linear case and the maximum sum from the circular case.

Here's the complete Python program implementing this approach:

```python
def kadane(arr):
    max_ending_here = arr[0]
    max_so_far = arr[0]
    
    for x in arr[1:]:
        max_ending_here = max(x, max_ending_here + x)
        max_so_far = max(max_so_far, max_ending_here)
    
    return max_so_far

def max_circular_subarray_sum(arr):
    total_sum = sum(arr)
    min_subarray_sum = -kadane([-x for x in arr])  # Minimum subarray sum
    max_wrap_around = total_sum - min_subarray_sum
    
    return max_wrap_around

def max_sum_of_stretch(n, tiles):
    if n == 1:
        return tiles[0]
    
    # Maximum sum of non-circular subarray
    max_non_circular = kadane(tiles)
    
    # Maximum sum of circular subarray
    max_circular = max_circular_subarray_sum(tiles)
    
    return max(max_non_circular, max_circular)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    tiles = list(map(int, data[1:n+1]))
    
    result = max_sum_of_stretch(n, tiles)
    print(result)
```

### Explanation of the Code:
- **Kadane's Algorithm**: The `kadane` function computes the maximum subarray sum using a linear scan.
- **Circular Subarray Handling**: The `max_circular_subarray_sum` function calculates the total sum of the array and the minimum subarray sum (by negating the values and applying Kadane's algorithm). The maximum wrap-around sum is then derived from these values.
- **Main Logic**: The `max_sum_of_stretch` function combines both results to determine the overall maximum sum, considering both non-circular and circular stretches.
- **Input Handling**: The program reads input directly from standard input, which is suitable for competitive programming environments.

This solution efficiently handles the constraints provided, ensuring that it runs in linear time, O(n), which is optimal for the input size limits.