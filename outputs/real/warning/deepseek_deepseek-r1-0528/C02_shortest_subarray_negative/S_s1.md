To solve this problem, we need to find the shortest contiguous subarray (streak) in an array of daily running distances such that the sum of the subarray is at least a given value \( K \). If no such subarray exists, we return -1. 

### Approach
1. **Problem Analysis**: The problem requires processing an array of positive integers to find the smallest window (contiguous elements) where the sum of elements within the window is at least \( K \). Given the constraints (array size up to \( 2 \times 10^5 \) and \( K \) up to \( 10^9 \)), an efficient solution is necessary.
2. **Sliding Window Technique**: We use a sliding window approach to maintain a current window of elements. The window starts from the left and expands to the right by including new elements. If the sum of the current window meets or exceeds \( K \), we attempt to shrink the window from the left to find the smallest valid window.
3. **Complexity Analysis**: The algorithm processes each element exactly once (when expanding the window) and each element is removed at most once (when shrinking the window). This results in an overall time complexity of \( O(n) \), which is optimal for the given constraints.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    left = 0
    current_sum = 0
    min_length = n + 1
    
    for right in range(n):
        current_sum += a[right]
        while current_sum >= K:
            min_length = min(min_length, right - left + 1)
            current_sum -= a[left]
            left += 1
            
    print(-1 if min_length == n + 1 else min_length)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of days) and \( K \) (target sum). The subsequent values form the array \( a \) of daily running distances.
2. **Sliding Window Initialization**: We initialize `left` (start of the window), `current_sum` (sum of elements in the current window), and `min_length` (to track the smallest valid window found, initialized to \( n + 1 \) as a sentinel value).
3. **Expanding the Window**: For each element (from left to right), we expand the window by including the current element in `current_sum`.
4. **Shrinking the Window**: Whenever `current_sum` meets or exceeds \( K \), we update `min_length` with the current window size (right - left + 1). We then shrink the window from the left by subtracting the leftmost element and moving the `left` pointer rightwards until `current_sum` is less than \( K \).
5. **Output Result**: After processing all elements, if `min_length` remains \( n + 1 \) (indicating no valid window was found), we print -1. Otherwise, we print the smallest window length found.

This approach efficiently processes the array in linear time, leveraging the sliding window technique to dynamically adjust the window size while tracking the smallest valid subarray.