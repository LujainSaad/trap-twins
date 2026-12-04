Here's a complete Python program that solves the problem of counting non-empty contiguous subarrays whose sum is at most K. The program uses a two-pointer technique (also known as the sliding window approach) to efficiently count the valid subarrays.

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
        
        # All subarrays ending at 'right' and starting from 'left' to 'right' are valid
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

1. **Function Definition**: The function `count_subarrays_with_sum_at_most_k` takes three parameters: the number of elements `n`, the maximum sum `K`, and the list of integers `arr`.

2. **Two Pointers**: We maintain two pointers, `left` and `right`, to represent the current window of the subarray. `current_sum` keeps track of the sum of the elements in the current window.

3. **Expanding the Window**: We iterate over the array with the `right` pointer. For each element, we add it to `current_sum`.

4. **Shrinking the Window**: If `current_sum` exceeds `K`, we increment the `left` pointer to reduce the window size until `current_sum` is less than or equal to `K`.

5. **Counting Valid Subarrays**: For each position of `right`, the number of valid subarrays that end at `right` and have a sum at most `K` is `(right - left + 1)`. This is because all subarrays starting from any index between `left` and `right` (inclusive) and ending at `right` are valid.

6. **Input Handling**: The program reads input from standard input, splits it into manageable parts, and converts the necessary parts into integers.

7. **Output**: Finally, it prints the count of valid subarrays.

### Complexity:
- The time complexity of this approach is O(n) since each element is processed at most twice (once by the `right` pointer and once by the `left` pointer).
- The space complexity is O(1) since we are using a constant amount of extra space.