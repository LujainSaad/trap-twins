To solve the problem of finding the maximum sum of a non-empty stretch of consecutive tiles in a circular arrangement, we can break the problem down into two main parts:

1. **Finding the maximum subarray sum in a linear array**: This can be efficiently done using Kadane's algorithm, which runs in O(n) time.

2. **Handling the circular nature of the array**: To account for the circular arrangement, we can consider the maximum sum that wraps around. This can be achieved by calculating the total sum of the array and then subtracting the minimum subarray sum (which represents the elements that are not included in the maximum wrapping subarray).

Here's how we can implement this in Python:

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
    
    # The maximum circular sum is total_sum - min_kadane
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

2. **min_subarray_sum**: This function similarly finds the minimum sum of a contiguous subarray, which is used to calculate the maximum sum of the circular subarray.

3. **max_circular_subarray_sum**: This function calculates the total sum of the array, finds the maximum subarray sum using Kadane's algorithm, and finds the minimum subarray sum. It then checks if the total sum equals the minimum subarray sum (which would mean all elements are negative), in which case it returns the maximum found by Kadane's algorithm. Otherwise, it computes the maximum circular sum.

4. **main**: This function handles input and output. It reads the number of tiles and their respective values, then calls the function to compute the maximum sum and prints the result.

### Complexity:
- The time complexity of this solution is O(n), which is efficient given the constraints (up to 200,000 tiles).
- The space complexity is O(1) since we are using a constant amount of extra space.