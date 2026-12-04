To solve the problem of finding the maximum sum of a non-empty stretch of consecutive tiles in a circular arrangement, we can break the problem down into two main parts:

1. **Finding the maximum subarray sum in a linear array**: This can be efficiently done using Kadane's algorithm, which runs in O(n) time.

2. **Handling the circular nature of the array**: To account for the circular arrangement, we can consider the maximum sum that can be obtained by wrapping around. This can be achieved by calculating the total sum of the array and subtracting the minimum subarray sum (which can also be found using a modified version of Kadane's algorithm).

The final result will be the maximum of the two values obtained from the above steps: the maximum subarray sum found in the linear case and the maximum sum obtained by wrapping around.

Here's the complete Python program that implements this logic:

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
    
    # If all numbers are negative, return the max_kadane
    if total_sum == min_kadane:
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
1. **max_subarray_sum**: This function implements Kadane's algorithm to find the maximum sum of a contiguous subarray.
2. **min_subarray_sum**: This function is similar to `max_subarray_sum`, but it finds the minimum sum of a contiguous subarray.
3. **max_circular_subarray_sum**: This function calculates the total sum of the array, finds the maximum subarray sum using Kadane's algorithm, and the minimum subarray sum. It then computes the maximum circular subarray sum by considering the total sum minus the minimum subarray sum.
4. **main**: This function reads input, processes it, and prints the result.

### Complexity:
- The time complexity of the solution is O(n), which is efficient given the constraints.
- The space complexity is O(1) since we are using a constant amount of extra space. 

This program will correctly compute the maximum sum of a non-empty stretch of consecutive tiles, even when considering the circular nature of the arrangement.