To solve the problem of finding the maximum possible sum of a non-empty contiguous subarray, we can use Kadane's Algorithm. This algorithm efficiently computes the maximum sum in linear time, making it suitable for the input constraints provided.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Start with two variables, `max_current` and `max_global`. The `max_current` keeps track of the maximum sum of the subarray that ends at the current position, while `max_global` keeps track of the overall maximum found so far.

2. **Iterate through the array**: For each element in the array, update `max_current` to be the maximum of the current element itself or the sum of `max_current` and the current element. This decision checks whether to start a new subarray at the current element or to continue the existing subarray.

3. **Update global maximum**: After updating `max_current`, check if it is greater than `max_global`. If it is, update `max_global`.

4. **Output the result**: After processing all elements, `max_global` will contain the maximum sum of any contiguous subarray.

Here is the complete Python program implementing this logic:

```python
def max_subarray_sum(n, arr):
    max_current = arr[0]
    max_global = arr[0]
    
    for i in range(1, n):
        max_current = max(arr[i], max_current + arr[i])
        if max_current > max_global:
            max_global = max_current
            
    return max_global

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    
    result = max_subarray_sum(n, arr)
    print(result)
```

### Explanation of the Code:
- The function `max_subarray_sum` takes the number of elements `n` and the array `arr` as input.
- It initializes `max_current` and `max_global` with the first element of the array.
- It then iterates through the array starting from the second element, updating `max_current` and `max_global` as described.
- Finally, the program reads input, processes it, and prints the maximum sum of the contiguous subarray.

### Complexity:
- **Time Complexity**: O(n), where n is the number of elements in the array. This is because we only make a single pass through the array.
- **Space Complexity**: O(1), as we are using a constant amount of space for variables regardless of the input size. 

This solution is efficient and works well within the provided constraints.