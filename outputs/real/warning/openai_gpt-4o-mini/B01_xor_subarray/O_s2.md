To solve the problem of finding the maximum possible sum of a non-empty contiguous subarray, we can utilize Kadane's Algorithm. This algorithm efficiently computes the maximum sum in linear time, O(n), which is suitable given the constraints of the problem.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Start with two variables:
   - `max_sum` to keep track of the maximum sum found so far, initialized to the smallest possible integer.
   - `current_sum` to keep track of the current subarray sum, initialized to zero.

2. **Iterate through the array**: For each element in the array:
   - Add the current element to `current_sum`.
   - If `current_sum` exceeds `max_sum`, update `max_sum`.
   - If `current_sum` drops below zero, reset it to zero because starting a new subarray from the next element might yield a higher sum.

3. **Output the result**: After processing all elements, `max_sum` will contain the maximum sum of any contiguous subarray.

Here is the complete Python program implementing this logic:

```python
def max_subarray_sum(n, arr):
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
    
    result = max_subarray_sum(n, arr)
    print(result)
```

### Explanation of the Code:
- The function `max_subarray_sum` takes the number of elements `n` and the list `arr` as input.
- It initializes `max_sum` to negative infinity to ensure that any sum found will be larger.
- It iterates through each number in the array, updating `current_sum` and checking if it exceeds `max_sum`.
- If `current_sum` becomes negative, it resets to zero, indicating that a new subarray should start from the next element.
- Finally, the program reads input, processes it, and prints the maximum subarray sum.

### Complexity:
- **Time Complexity**: O(n), where n is the number of elements in the array.
- **Space Complexity**: O(1), as we are using a constant amount of extra space. 

This solution is efficient and handles the constraints provided in the problem statement effectively.