To solve the problem of finding the maximum sum of a non-empty stretch of consecutive tiles in a circular arrangement, we can break the problem down into two main parts:

1. **Finding the maximum subarray sum using Kadane's algorithm**: This will help us find the maximum sum of a contiguous subarray that does not wrap around.
  
2. **Finding the maximum sum of a subarray that does wrap around**: This can be achieved by calculating the total sum of the array and subtracting the minimum subarray sum (which can also be found using a modified Kadane's algorithm).

The final result will be the maximum of the two sums calculated above. Here’s how we can implement this in Python:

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
    
    # If all numbers are negative, return the maximum found in max_kadane
    if total_sum == min_kadane:
        return max_kadane
    
    return max(max_kadane, total_sum - min_kadane)

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    arr = list(map(int, data[1].split()))
    
    result = max_circular_subarray_sum(arr)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **max_subarray_sum**: This function implements Kadane's algorithm to find the maximum sum of a contiguous subarray.

2. **min_subarray_sum**: This function is similar to `max_subarray_sum`, but it finds the minimum sum of a contiguous subarray.

3. **max_circular_subarray_sum**: This function calculates the total sum of the array and uses the two helper functions to find the maximum sum of non-wrapping and wrapping subarrays. If all elements are negative (which means the total sum equals the minimum subarray sum), it returns the maximum found in `max_kadane`.

4. **main**: This function handles input and output. It reads the number of tiles and their respective values, then computes and prints the maximum sum.

### Complexity:
- The time complexity of this solution is O(n), which is efficient given the constraints (up to 200,000 tiles).
- The space complexity is O(1) since we are using a constant amount of extra space.