Here's a complete Python program that solves the problem of finding the maximum sum of a non-empty run of consecutive days' temperature changes. The program uses Kadane's algorithm, which efficiently computes the maximum subarray sum in linear time.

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
    
    n = int(data[0])
    temperatures = list(map(int, data[1].split()))
    
    result = max_subarray_sum(temperatures)
    print(result)
```

### Explanation:
1. **Function `max_subarray_sum(arr)`**: This function implements Kadane's algorithm to find the maximum sum of a contiguous subarray.
   - It initializes two variables: `max_current` (the maximum sum of the subarray ending at the current position) and `max_global` (the overall maximum found so far).
   - It iterates through the array, updating `max_current` to be either the current element itself or the sum of `max_current` and the current element, whichever is larger.
   - If `max_current` exceeds `max_global`, it updates `max_global`.

2. **Main block**:
   - Reads input from standard input.
   - The first line contains the number of days `n`, and the second line contains the temperature changes.
   - It converts the temperature changes into a list of integers and calls the `max_subarray_sum` function to compute the result.
   - Finally, it prints the result.

### Usage:
To run this program, you can provide input through standard input, or you can redirect input from a file or other source. The program will output the maximum sum of the temperature changes for any non-empty consecutive subarray.