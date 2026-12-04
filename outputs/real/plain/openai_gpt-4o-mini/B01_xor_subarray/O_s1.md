Here's a complete Python program that solves the problem of finding the maximum possible sum of a non-empty contiguous subarray using Kadane's algorithm. This algorithm efficiently computes the maximum subarray sum in linear time, making it suitable for the problem's constraints.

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

### Explanation:
1. **Function `max_subarray_sum(arr)`**: This function implements Kadane's algorithm.
   - It initializes `max_sum` to negative infinity to ensure that any sum found will be larger.
   - It iterates through each number in the array, updating the `current_sum`.
   - If `current_sum` exceeds `max_sum`, it updates `max_sum`.
   - If `current_sum` drops below zero, it resets `current_sum` to zero, as starting a new subarray might yield a higher sum.

2. **Main Block**:
   - Reads input from standard input.
   - The first line contains the number of elements `n`.
   - The second line contains the array elements.
   - It calls the `max_subarray_sum` function and prints the result.

### Usage:
To use this program, you can run it in an environment where you can provide input through standard input. For example, you can redirect input from a file or use a terminal to input the values directly.