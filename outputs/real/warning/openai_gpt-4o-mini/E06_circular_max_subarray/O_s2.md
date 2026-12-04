To solve the problem of finding the maximum sum of a contiguous subarray from a list of integers, we can utilize Kadane's Algorithm. This algorithm efficiently computes the maximum sum in linear time, which is suitable given the constraints of the problem.

Here's a breakdown of how Kadane's Algorithm works:
1. Initialize two variables: `max_current` to keep track of the maximum sum of the subarray that ends at the current position, and `max_global` to store the overall maximum found so far.
2. Iterate through the array, updating `max_current` by adding the current element. If `max_current` becomes negative, reset it to zero (or the current element if we want to allow single-element subarrays).
3. Update `max_global` whenever `max_current` exceeds it.

This approach ensures that we consider all possible contiguous subarrays while maintaining an efficient O(n) time complexity.

Here is the complete Python program implementing this solution:

```python
def max_lucky_stretch():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    a = list(map(int, data[1].split()))
    
    max_current = a[0]
    max_global = a[0]
    
    for i in range(1, n):
        max_current = max(a[i], max_current + a[i])
        if max_current > max_global:
            max_global = max_current
    
    print(max_global)

if __name__ == "__main__":
    max_lucky_stretch()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially with larger inputs.
- The first line gives us the number of tiles, `n`, and the second line contains the tile values.
- We initialize `max_current` and `max_global` with the first tile's value.
- We loop through the array starting from the second element, updating `max_current` and `max_global` as described.
- Finally, we print the maximum sum found.

### Example Usage:
If you run the program and provide the input:
```
4
5 -3 -2 5
```
It will output:
```
5
```
This indicates that the maximum sum of a contiguous subarray is 5, which corresponds to the single element `5` in the array.