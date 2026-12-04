Here's a complete Python program that solves the problem of finding the maximum possible sum of a non-empty contiguous subarray using Kadane's algorithm. This algorithm efficiently computes the result in linear time, which is suitable given the constraints.

```python
def max_subarray_sum(arr):
    max_sum = current_sum = arr[0]
    
    for num in arr[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    
    return max_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])  # Read the number of elements
    arr = list(map(int, data[1].split()))  # Read the array of integers
    
    result = max_subarray_sum(arr)
    print(result)
```

### Explanation:
1. **Function `max_subarray_sum(arr)`**:
   - Initializes `max_sum` and `current_sum` with the first element of the array.
   - Iterates through the array starting from the second element.
   - For each element, it updates `current_sum` to be either the current element itself or the sum of `current_sum` and the current element, whichever is larger. This step effectively decides whether to start a new subarray or to continue the existing one.
   - Updates `max_sum` if `current_sum` exceeds the current `max_sum`.

2. **Main block**:
   - Reads input from standard input.
   - The first line contains the number of elements, and the second line contains the elements of the array.
   - Calls the `max_subarray_sum` function and prints the result.

### Usage:
To run this program, you would typically provide input in the specified format. For example, you can run it in an environment that allows you to provide standard input or redirect input from a file.