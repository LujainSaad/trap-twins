To solve this problem, we need to find the length of the shortest non-empty contiguous subarray in a given array of integers where the sum of the subarray elements is at least a given integer \( K \). If no such subarray exists, we should return -1.

### Approach
1. **Problem Analysis**: The problem requires processing an array of positive integers to find the smallest subarray (contiguous elements) whose sum is at least \( K \). Given the constraints (array size up to \( 2 \times 10^5 \)), an efficient solution is necessary.
2. **Intuition**: Since all elements are positive, we can use a sliding window technique. The idea is to maintain a window that expands by including elements from the right and contracts from the left whenever the sum of the current window meets or exceeds \( K \). This approach efficiently tracks the minimal window length that satisfies the sum condition.
3. **Algorithm Selection**: The sliding window technique is chosen for its \( O(n) \) time complexity, where each element is processed at most twice (once when added to the window and once when removed). This efficiency is crucial given the problem constraints.
4. **Steps**:
   - Initialize two pointers, `left` and `right`, both starting at 0, to represent the current window.
   - Expand the window by moving the `right` pointer, adding each element to a running total.
   - Whenever the running total is at least \( K \), update the minimal length of the valid subarray and shrink the window from the left by moving the `left` pointer and subtracting the leftmost element from the total.
   - Continue this process until all elements are processed.
   - If no valid subarray is found, return -1; otherwise, return the minimal length found.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    left = 0
    total = 0
    min_length = n + 1
    
    for right in range(n):
        total += a[right]
        while total >= K:
            current_length = right - left + 1
            if current_length < min_length:
                min_length = current_length
            total -= a[left]
            left += 1
            
    print(min_length if min_length != n + 1 else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (the target sum). The subsequent values form the array.
2. **Sliding Window Initialization**: The `left` pointer starts at 0, and `total` is initialized to 0 to keep track of the current window's sum. `min_length` is set to \( n + 1 \) (an impossible length) to later determine if no valid subarray was found.
3. **Window Expansion**: The `right` pointer iterates through each element, adding the current element to `total`.
4. **Window Shrinking**: Whenever `total` meets or exceeds \( K \), the current window length (`right - left + 1`) is compared with `min_length` to update it if a smaller valid window is found. The window is then shrunk from the left by subtracting the leftmost element and moving the `left` pointer rightwards.
5. **Result Handling**: After processing all elements, if `min_length` remains \( n + 1 \), it means no valid subarray was found, and -1 is printed. Otherwise, the minimal length is printed.

This approach efficiently processes the array in linear time, making it optimal for large input sizes.