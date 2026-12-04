
To solve this problem, we need to find the shortest consecutive subarray (streak) in an array of daily running distances where the sum of the distances is at least a given value \( K \). If no such subarray exists, we return -1.

### Approach
1. **Problem Analysis**: The problem requires finding the minimal length of a contiguous subarray whose sum is at least \( K \). Given the constraints (array size up to \( 2 \times 10^5 \) and \( K \) up to \( 10^9 \)), an efficient solution is necessary.
2. **Sliding Window Technique**: We use a sliding window approach to maintain a window of elements whose sum is at least \( K \). The window starts from the left and expands by including elements from the right. If the sum of the current window meets or exceeds \( K \), we then try to minimize the window size by moving the left pointer forward until the sum falls below \( K \). This ensures that for each position of the right pointer, we find the smallest valid window ending at that position.
3. **Complexity**: The algorithm runs in \( O(n) \) time since each element is processed exactly once by both pointers (left and right). The space complexity is \( O(1) \) as we only use a few extra variables.

### Solution Code
```python
import sys

def main():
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
            
    print(min_length if min_length <= n else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of days) and \( K \) (target sum). The subsequent values form the array of daily distances.
2. **Initialization**: We initialize `left` (start of the window), `current_sum` (sum of the current window), and `min_length` (to track the minimal valid window length, initialized to \( n + 1 \) which is larger than any possible valid window).
3. **Sliding Window**:
   - **Expanding the Window**: For each element (from left to right), we add its value to `current_sum`.
   - **Shrinking the Window**: Whenever `current_sum` meets or exceeds \( K \), we update `min_length` to the minimum of its current value and the current window size (\( right - left + 1 \)). We then subtract the leftmost element from `current_sum` and move the left pointer forward to shrink the window from the left. This continues until `current_sum` is less than \( K \).
4. **Output Result**: After processing all elements, if `min_length` remains \( n + 1 \) (indicating no valid subarray was found), we print -1. Otherwise, we print the minimal length found.

This approach efficiently finds the shortest streak of days where the total distance run is at least \( K \) by leveraging the sliding window technique, ensuring optimal performance even for large input sizes.