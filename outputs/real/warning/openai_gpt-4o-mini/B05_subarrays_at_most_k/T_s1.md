To solve the problem of counting the number of non-empty contiguous subarrays whose sum is at most K, we can utilize a two-pointer (or sliding window) approach. This method is efficient and well-suited for the constraints provided, allowing us to handle the maximum input sizes within a reasonable time.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: We will maintain two pointers, `start` and `end`, to represent the current subarray. We will also keep track of the current sum of the elements in the subarray.

2. **Expanding the Window**: We will expand the `end` pointer to include more elements in the subarray. For each new element added, we will update the current sum.

3. **Shrinking the Window**: If the current sum exceeds K, we will increment the `start` pointer to reduce the size of the subarray until the sum is less than or equal to K.

4. **Counting Valid Subarrays**: For each position of the `end` pointer, if the current sum is valid (i.e., ≤ K), all subarrays ending at `end` and starting from any index between `start` and `end` are valid. The number of such subarrays is `(end - start + 1)`.

5. **Output the Result**: Finally, we will print the total count of valid subarrays.

Here's the complete Python program implementing this logic:

```python
def count_subarrays_with_sum_at_most_k(n, K, arr):
    start = 0
    current_sum = 0
    count = 0
    
    for end in range(n):
        current_sum += arr[end]
        
        while current_sum > K and start <= end:
            current_sum -= arr[start]
            start += 1
        
        # All subarrays from start to end are valid
        count += (end - start + 1)
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:n+2]))
    
    result = count_subarrays_with_sum_at_most_k(n, K, arr)
    print(result)
```

### Explanation of the Code:
- We define a function `count_subarrays_with_sum_at_most_k` that takes the number of elements `n`, the budget `K`, and the list of integers `arr`.
- We use a loop to iterate through each element with the `end` pointer.
- The inner `while` loop adjusts the `start` pointer whenever the `current_sum` exceeds `K`.
- We count the valid subarrays by adding `(end - start + 1)` to our total count.
- Finally, we read input, call the function, and print the result.

This approach runs in O(n) time complexity, which is efficient given the constraints.