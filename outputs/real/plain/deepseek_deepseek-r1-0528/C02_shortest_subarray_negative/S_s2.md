To solve this problem, we need to find the shortest consecutive streak of days where the total distance run by the runner is at least K meters. If no such streak exists, we should return -1. The solution involves efficiently processing the list of daily distances to determine the minimal window that meets the requirement.

### Approach
1. **Problem Analysis**: The problem requires finding the smallest subarray (consecutive elements) in an array of positive integers such that the sum of the subarray elements is at least K. Given the constraints (n up to 200,000), a brute-force approach checking all possible subarrays would be too slow (O(n^2)).
2. **Sliding Window Technique**: We use a sliding window approach to maintain a window of elements that meets the sum condition (sum >= K). The window starts from the left and expands to the right by including new elements. Whenever the sum meets or exceeds K, we try to shrink the window from the left to find the smallest valid window.
3. **Algorithm Steps**:
   - Initialize two pointers, `left` and `right`, to represent the current window's start and end.
   - Expand the window by moving the `right` pointer and adding the element at `right` to the current sum.
   - While the current sum is at least K, update the minimal window length if the current window is smaller. Then, shrink the window from the left by subtracting the leftmost element and moving the `left` pointer forward.
   - Continue this process until all elements are processed.
   - If no valid window is found, return -1; otherwise, return the minimal window length.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    min_length = n + 1
    left = 0
    current_sum = 0
    
    for right in range(n):
        current_sum += arr[right]
        
        while current_sum >= K:
            min_length = min(min_length, right - left + 1)
            current_sum -= arr[left]
            left += 1
            
    print(-1 if min_length == n + 1 else min_length)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of days) and `K` (target distance). The subsequent values form the list of daily distances.
2. **Initialization**: `min_length` is initialized to a value larger than the maximum possible window size (`n + 1`). This helps in determining if any valid window was found later. The `left` pointer starts at 0, and `current_sum` is initialized to 0.
3. **Sliding Window Processing**:
   - **Expanding the Window**: The `right` pointer moves from left to right, adding each element to `current_sum`.
   - **Shrinking the Window**: Whenever `current_sum` meets or exceeds `K`, the algorithm checks if the current window (from `left` to `right`) is the smallest found so far. It then shrinks the window from the left by subtracting the leftmost element and moving the `left` pointer forward until the sum is below `K`.
4. **Output Result**: After processing all elements, if `min_length` remains `n + 1`, it means no valid window was found, and -1 is printed. Otherwise, the minimal window length is printed.

This approach efficiently processes the array in O(n) time, as each element is processed at most twice (once when added to the window and once when removed). The space complexity is O(1) additional space, making it optimal for large inputs.