Here is a complete Python 3 program that solves the problem of finding the maximum possible sum of a non-empty contiguous subarray using Kadane's algorithm. This algorithm efficiently computes the result in linear time, which is suitable given the constraints.

```python
def max_subarray_sum(arr):
    max_sum = float('-inf')
    current_sum = 0
    
    for num in arr:
        current_sum += num
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < 0:
            current_sum = 0
            
    return max_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    arr = list(map(int, data[1].split()))
    
    result = max_subarray_sum(arr)
    print(result)
```

### Explanation of the Code:
1. **Function `max_subarray_sum(arr)`**: This function implements Kadane's algorithm.
   - It initializes `max_sum` to negative infinity to handle cases where all numbers are negative.
   - It iterates through each number in the array, updating the `current_sum`.
   - If `current_sum` exceeds `max_sum`, it updates `max_sum`.
   - If `current_sum` drops below zero, it resets `current_sum` to zero, as starting a new subarray might yield a better result.

2. **Main Block**:
   - Reads input from standard input.
   - The first line contains the integer `n`, the number of elements in the array.
   - The second line contains the array elements.
   - It calls the `max_subarray_sum` function with the array and prints the result.

### Usage:
To use this program, you can run it in an environment that allows reading from standard input, such as a terminal or an online coding platform that supports Python. You can provide input in the specified format, and it will output the maximum sum of a contiguous subarray.