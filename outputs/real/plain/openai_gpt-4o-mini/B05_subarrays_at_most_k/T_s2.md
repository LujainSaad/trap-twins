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

2. **Two-Pointer Technique**:
   - We maintain two pointers, `left` and `right`. The `right` pointer iterates through the array, while the `left` pointer adjusts to ensure that the sum of the current window (from `left` to `right`) does not exceed `K`.
   - We keep a running total of the current sum of the window.

3. **Counting Valid Subarrays**:
   - For each position of `right`, if the current sum exceeds `K`, we increment the `left` pointer until the sum is valid again.
   - The number of valid subarrays that end at `right` is `(right - left + 1)`, which counts all subarrays starting from `left` to `right`.

4. **Input Handling**: The program reads from standard input, splits the input into manageable parts, and converts them into integers as needed.

5. **Output**: Finally, the result is printed, which is the total count of valid subarrays.

### Complexity:
- The time complexity of this solution is O(n) since each element is processed at most twice (once by the `right` pointer and once by the `left` pointer).
- The space complexity is O(1) since we are using a fixed amount of extra space. 

This approach efficiently handles the constraints provided in the problem statement.