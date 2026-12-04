To solve the problem of finding the length of the shortest contiguous subarray whose sum is at least K, we can utilize a sliding window approach combined with prefix sums. This method is efficient and works well within the constraints provided.

Here's a step-by-step breakdown of the approach:

1. **Initialize Variables**: We'll maintain a variable to keep track of the current sum of the elements in the window and another variable to store the minimum length of the subarray found.

2. **Sliding Window Technique**: We'll use two pointers (or indices) to represent the current window of elements. The right pointer will expand the window by adding elements to the current sum, while the left pointer will contract the window from the left side when the current sum meets or exceeds K.

3. **Update Minimum Length**: Whenever the current sum is greater than or equal to K, we check if the length of the current window is the smallest we've found so far and update our minimum length accordingly.

4. **Edge Cases**: If we finish processing all elements and haven't found any valid subarray, we return -1.

Here’s the complete Python program implementing this logic:

```python
def min_subarray_length(n, K, a):
    left = 0
    current_sum = 0
    min_length = float('inf')

    for right in range(n):
        current_sum += a[right]

        while current_sum >= K:
            min_length = min(min_length, right - left + 1)
            current_sum -= a[left]
            left += 1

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
- We define a function `min_subarray_length` that takes the number of elements `n`, the target sum `K`, and the list of integers `a`.
- We initialize `left` to 0, `current_sum` to 0, and `min_length` to infinity.
- We iterate through the array with the `right` pointer, adding each element to `current_sum`.
- Inside the loop, we check if `current_sum` is at least `K`. If it is, we update `min_length` and then move the `left` pointer to potentially find a smaller valid subarray.
- Finally, we check if `min_length` was updated from infinity and return the result accordingly.

### Complexity:
- **Time Complexity**: O(n), where n is the number of elements in the array. Each element is processed at most twice (once by the right pointer and once by the left pointer).
- **Space Complexity**: O(1), as we are using a constant amount of extra space. 

This solution efficiently finds the shortest subarray with a sum of at least K, adhering to the problem's constraints.