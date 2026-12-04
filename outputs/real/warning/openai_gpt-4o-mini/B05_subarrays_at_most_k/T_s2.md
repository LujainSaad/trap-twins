To solve the problem of counting the non-empty contiguous subarrays whose sum is at most K, we can utilize a two-pointer (or sliding window) technique. This approach allows us to efficiently find the valid subarrays without having to check each possible subarray individually, which would be computationally expensive.

Here's a step-by-step breakdown of the approach:

1. **Initialize Pointers and Variables**: We'll use two pointers, `left` and `right`, to represent the current window of the subarray. We'll also maintain a variable `current_sum` to keep track of the sum of the elements within the window.

2. **Expand the Window**: We'll start with both pointers at the beginning of the array. We'll expand the `right` pointer to include more elements in our current window and update the `current_sum`.

3. **Contract the Window**: If at any point `current_sum` exceeds K, we'll move the `left` pointer to the right until `current_sum` is less than or equal to K again. This ensures that all subarrays formed between `left` and `right` pointers have sums that are valid.

4. **Count Valid Subarrays**: For each position of the `right` pointer, if the sum is valid, all subarrays ending at `right` and starting from any index between `left` and `right` are valid. The number of such subarrays is `(right - left + 1)`.

5. **Output the Result**: Finally, we sum up all the counts of valid subarrays and print the result.

Here is the complete Python program implementing the above logic:

```python
def count_subarrays_with_sum_at_most_k(n, K, arr):
    left = 0
    current_sum = 0
    count = 0
    
    for right in range(n):
        current_sum += arr[right]
        
        while current_sum > K and left <= right:
            current_sum -= arr[left]
            left += 1
        
        # All subarrays from left to right are valid
        count += (right - left + 1)
    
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
- The function `count_subarrays_with_sum_at_most_k` takes the number of elements `n`, the budget `K`, and the list of integers `arr`.
- We maintain a sliding window using two pointers (`left` and `right`). The `current_sum` variable keeps track of the sum of the current window.
- We iterate through the array with the `right` pointer, expanding the window and adjusting the `left` pointer when necessary to ensure the sum remains within the limit.
- For each valid position of `right`, we count the number of valid subarrays and accumulate this count.
- Finally, we read input, call the function, and print the result.

This approach runs in O(n) time complexity, making it efficient for the input constraints provided.