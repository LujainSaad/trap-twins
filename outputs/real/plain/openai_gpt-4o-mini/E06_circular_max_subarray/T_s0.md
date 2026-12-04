To solve the problem of finding the maximum sum of a non-empty stretch of consecutive tiles in a circular arrangement, we can break the problem down into two main parts:

1. **Finding the maximum subarray sum in a linear array**: This can be efficiently done using Kadane's algorithm, which runs in O(n) time.

2. **Handling the circular nature of the array**: To account for the circular arrangement, we can consider the maximum sum that wraps around. This can be achieved by calculating the total sum of the array and subtracting the minimum subarray sum (which represents the elements that are not included in the maximum wrapping subarray).

The overall maximum sum will then be the maximum of:
- The maximum subarray sum found using Kadane's algorithm.
- The total sum of the array minus the minimum subarray sum (only if the total sum is not equal to the minimum subarray sum, which would mean all elements are negative).

Here’s the complete Python program implementing this logic:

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

def max_circular_subarray_sum(arr):
    total_sum = sum(arr)
    max_kadane = max_subarray_sum(arr)
    min_kadane = min_subarray_sum(arr)
    
    # If all numbers are negative, return the maximum found by Kadane's algorithm
    if total_sum == min_kadane:
        return max_kadane
    
    # Otherwise, return the maximum of the two cases
    return max(max_kadane, total_sum - min_kadane)

def main():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    
    result = max_circular_subarray_sum(arr)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- **max_subarray_sum**: This function implements Kadane's algorithm to find the maximum sum of a contiguous subarray.
- **min_subarray_sum**: This function finds the minimum sum of a contiguous subarray, which is used to calculate the maximum circular subarray sum.
- **max_circular_subarray_sum**: This function calculates the total sum of the array and uses the results from the previous two functions to determine the maximum sum considering both linear and circular cases.
- **main**: This function reads input, processes it, and prints the result.

### Complexity:
- The time complexity of this solution is O(n), which is efficient given the constraints (up to 200,000 tiles).
- The space complexity is O(1) since we are using a constant amount of extra space.