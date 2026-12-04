To solve this problem, we need to find the shortest consecutive streak of days where the total distance run is at least K meters. The solution involves efficiently processing the sequence of daily distances to determine the minimal length of such a streak or return -1 if no such streak exists.

### Approach
1. **Problem Analysis**: The problem requires processing an array of daily running distances to find the smallest window (consecutive days) where the sum of distances in the window is at least K. Given the constraints (n up to 200,000 and K up to 10^9), an efficient O(n) solution is necessary.
2. **Sliding Window Technique**: We use a sliding window approach with two pointers (left and right) to dynamically adjust the window size. The right pointer expands the window by including new elements, while the left pointer contracts the window from the left once the sum meets or exceeds K.
3. **Algorithm**:
   - Initialize `left` pointer to 0, `current_sum` to 0, and `min_length` to a value larger than the maximum possible streak length (n+1).
   - Iterate over the array with the `right` pointer:
     - Add the current element to `current_sum`.
     - While `current_sum` is at least K, update `min_length` to the minimum of its current value and the current window size (right - left + 1). Subtract the leftmost element from `current_sum` and move the `left` pointer rightwards.
   - After processing all elements, if `min_length` remains unchanged (indicating no valid streak was found), return -1. Otherwise, return `min_length`.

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
            
    print(min_length if min_length <= n else -1)

if __name__ == "__main__":
    main()
```

### Explanation
- **Initialization**: The code reads input values for `n` (number of days) and `K` (target distance). The daily distances are stored in an array `a`.
- **Sliding Window Setup**: The `left` pointer starts at 0, `current_sum` is initialized to 0, and `min_length` is set to `n + 1` (a value larger than any possible valid streak).
- **Processing Elements**: The `right` pointer iterates through each day:
  - The current day's distance is added to `current_sum`.
  - If `current_sum` meets or exceeds `K`, the loop adjusts the window from the left to find the smallest valid streak. The `min_length` is updated whenever a smaller valid streak is found.
- **Result Handling**: After processing all elements, if `min_length` remains `n + 1`, it means no valid streak was found, and the output is -1. Otherwise, the smallest valid streak length is printed.

This approach efficiently processes the array in linear time, making it optimal for large input sizes.