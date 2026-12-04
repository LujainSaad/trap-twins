Here's a complete Python program that solves the problem of counting the non-empty contiguous subarrays whose sum is at most K. The program uses a two-pointer technique (also known as the sliding window approach) to efficiently find the number of valid subarrays.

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

2. **Two Pointers**: We maintain two pointers, `left` and `right`, to represent the current subarray. The `right` pointer expands the window by moving to the right, while the `left` pointer shrinks the window from the left when the current sum exceeds `K`.

3. **Current Sum Calculation**: We keep a running total of the current sum of the elements between the `left` and `right` pointers.

4. **Count Valid Subarrays**: Whenever the current sum is valid (i.e., less than or equal to `K`), we count all subarrays that end at `right` and start anywhere from `left` to `right`. The number of such subarrays is `(right - left + 1)`.

5. **Input Handling**: The program reads input from standard input, splits it into manageable parts, and converts the necessary parts into integers.

6. **Output**: Finally, the result is printed, which is the count of valid subarrays.

### Complexity:
- **Time Complexity**: O(n), where n is the number of elements in the array. Each element is processed at most twice (once by the `right` pointer and once by the `left` pointer).
- **Space Complexity**: O(1), as we are using a constant amount of extra space.