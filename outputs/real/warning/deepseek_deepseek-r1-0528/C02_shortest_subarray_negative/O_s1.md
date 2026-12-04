
To solve this problem, we need to find the length of the shortest non-empty contiguous subarray in a given array of positive integers such that the sum of its elements is at least a given integer \( K \). If no such subarray exists, we should return -1.

### Approach
1. **Problem Analysis**: The problem requires finding the smallest window (contiguous subarray) in an array where the sum of elements in the window is at least \( K \). Given that all elements are positive, we can efficiently solve this using a sliding window technique.
2. **Sliding Window Technique**: We maintain a window defined by two pointers, `left` and `right`. The `right` pointer expands the window by including new elements, while the `left` pointer contracts the window from the left whenever the sum of the current window is at least \( K \). This ensures that we always have the smallest valid window ending at the current `right` pointer.
3. **Complexity Analysis**: The algorithm processes each element exactly once with the `right` pointer and each element is processed at most once by the `left` pointer. Thus, the time complexity is \( O(n) \), where \( n \) is the number of elements in the array. The space complexity is \( O(1) \) as we only use a few extra variables.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    min_len = n + 1
    left = 0
    current_sum = 0
    for right in range(n):
        current_sum += a[right]
        while current_sum >= K:
            min_len = min(min_len, right - left + 1)
            current_sum -= a[left]
            left += 1
            
    print(-1 if min_len == n + 1 else min_len)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (the target sum). The subsequent values form the array \( a \).
2. **Initialization**: We initialize `min_len` to \( n + 1 \) (a value larger than any possible valid subarray length) to keep track of the smallest valid window. The `left` pointer starts at 0, and `current_sum` is initialized to 0.
3. **Sliding Window**:
   - **Expanding the Window**: The `right` pointer iterates through each element, adding the current element to `current_sum`.
   - **Contracting the Window**: Whenever `current_sum` is at least \( K \), we update `min_len` with the current window size (`right - left + 1`). We then subtract the leftmost element from `current_sum` and move the `left` pointer rightwards to find a potentially smaller valid window.
4. **Output Result**: After processing all elements, if `min_len` remains \( n + 1 \), it means no valid subarray was found, and we print -1. Otherwise, we print the smallest valid subarray length found.

This approach efficiently narrows down the smallest valid window by leveraging the properties of positive integers and the sliding window technique, ensuring optimal performance even for large input sizes.