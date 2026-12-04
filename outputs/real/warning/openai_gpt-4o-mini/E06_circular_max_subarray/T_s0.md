To solve the problem of finding the maximum sum of a non-empty stretch of consecutive tiles in a circular arrangement, we can break the problem down into two main parts:

1. **Finding the maximum sum of a contiguous subarray in a linear array**: This can be efficiently done using Kadane's algorithm, which runs in O(n) time.

2. **Handling the circular nature of the array**: To account for the circular arrangement, we can consider the maximum sum of a subarray that wraps around. This can be achieved by calculating the total sum of the array and subtracting the minimum sum of a contiguous subarray (which represents the elements that are not included in the maximum wrapping subarray).

### Steps to Solve the Problem:

1. **Calculate the maximum subarray sum using Kadane's algorithm**.
2. **Calculate the total sum of the array**.
3. **Calculate the minimum subarray sum using a modified Kadane's algorithm**.
4. **The maximum sum for the circular case can be derived as `total_sum - min_subarray_sum`**.
5. **The final result will be the maximum of the two values obtained from the above steps**.

### Edge Cases:
- If all numbers are negative, the maximum sum should be the largest single element (which is handled by Kadane's algorithm).

Here is the complete Python program implementing the above logic:

```python
def max_subarray_sum(arr):
    max_ending_here = arr[0]
    max_so_far = arr[0]
    
    for x in arr[1:]:
        max_ending_here = max(x, max_ending_here + x)
        max_so_far = max(max_so_far, max_ending_here)
    
    return max_so_far

def min_subarray_sum(arr):
    min_ending_here = arr[0]
    min_so_far = arr[0]
    
    for x in arr[1:]:
        min_ending_here = min(x, min_ending_here + x)
        min_so_far = min(min_so_far, min_ending_here)
    
    return min_so_far

def max_circular_subarray_sum(arr):
    total_sum = sum(arr)
    max_kadane = max_subarray_sum(arr)
    min_kadane = min_subarray_sum(arr)
    
    if total_sum == min_kadane:  # This means all elements are negative
        return max_kadane
    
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
- The `max_subarray_sum` function implements Kadane's algorithm to find the maximum sum of a contiguous subarray.
- The `min_subarray_sum` function is similar but finds the minimum sum of a contiguous subarray.
- The `max_circular_subarray_sum` function calculates the total sum of the array and uses the results from the previous two functions to determine the maximum sum considering the circular nature of the array.
- The `main` function reads input, processes it, and prints the result.

This solution efficiently handles the constraints provided, ensuring that it runs in O(n) time, which is suitable for the input limits.