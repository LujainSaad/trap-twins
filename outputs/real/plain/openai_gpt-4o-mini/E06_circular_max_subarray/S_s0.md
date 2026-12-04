To solve the problem of finding the maximum sum of a contiguous subarray from a list of temperature changes, we can use Kadane's Algorithm. This algorithm efficiently computes the maximum sum in linear time, which is suitable given the constraints of the problem.

Here's the complete Python program that implements this solution:

```python
def max_subarray_sum(arr):
    max_current = max_global = arr[0]
    
    for i in range(1, len(arr)):
        max_current = max(arr[i], max_current + arr[i])
        if max_current > max_global:
            max_global = max_current
            
    return max_global

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])  # Read the number of days
    temperatures = list(map(int, data[1].split()))  # Read the temperature changes
    
    result = max_subarray_sum(temperatures)
    print(result)
```

### Explanation of the Code:

1. **Function `max_subarray_sum(arr)`**:
   - This function implements Kadane's Algorithm.
   - It initializes `max_current` and `max_global` to the first element of the array.
   - It iterates through the array starting from the second element, updating `max_current` to be either the current element itself or the sum of `max_current` and the current element (whichever is larger).
   - If `max_current` exceeds `max_global`, it updates `max_global`.
   - Finally, it returns `max_global`, which holds the maximum sum of any contiguous subarray.

2. **Main Execution Block**:
   - It reads input from standard input, which is expected to be formatted as specified (first line is the number of days, second line is the temperature changes).
   - It converts the temperature changes into a list of integers.
   - It calls the `max_subarray_sum` function with the list of temperature changes and prints the result.

### Usage:
To use this program, you would typically run it in an environment where you can provide input through standard input, such as a terminal or an online coding platform that supports Python execution. The program will read the input, process it, and output the maximum sum of a contiguous subarray.