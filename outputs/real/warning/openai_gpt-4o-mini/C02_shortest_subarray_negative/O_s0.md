To solve the problem of finding the length of the shortest contiguous subarray whose sum is at least K, we can use a sliding window approach combined with a prefix sum technique. This allows us to efficiently track the sum of elements in the current window and adjust the window size dynamically.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We will maintain a variable to keep track of the current sum of the elements in the window and another variable to store the minimum length of the subarray found.

2. **Sliding Window**: We will use two pointers (or indices) to represent the start and end of the current window. We will expand the window by moving the end pointer to the right and adding the corresponding element to the current sum.

3. **Check Condition**: Whenever the current sum is greater than or equal to K, we will check if the current window length is the smallest we've found so far. If it is, we update our minimum length.

4. **Shrink the Window**: After checking the condition, we will move the start pointer to the right to try and find a smaller valid window, subtracting the element at the start pointer from the current sum.

5. **Output the Result**: After processing all elements, if we found a valid subarray, we print its length; otherwise, we print -1.

Here is the complete Python program implementing the above logic:

```python
def min_subarray_length(n, K, a):
    min_length = float('inf')
    current_sum = 0
    start = 0
    
    for end in range(n):
        current_sum += a[end]
        
        while current_sum >= K:
            min_length = min(min_length, end - start + 1)
            current_sum -= a[start]
            start += 1
            
    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:n+2]))
    
    result = min_subarray_length(n, K, a)
    print(result)
```

### Explanation of the Code:
- The function `min_subarray_length` takes the number of elements `n`, the target sum `K`, and the list of integers `a`.
- We initialize `min_length` to infinity to ensure any found length will be smaller.
- We iterate through the array with an `end` pointer, adding elements to `current_sum`.
- When `current_sum` meets or exceeds `K`, we check the length of the current window and attempt to shrink it from the left by moving the `start` pointer.
- Finally, we return the minimum length found or -1 if no valid subarray exists.

### Complexity:
- The time complexity of this approach is O(n) since each element is processed at most twice (once when added and once when removed).
- The space complexity is O(1) since we are using a fixed amount of extra space regardless of input size.