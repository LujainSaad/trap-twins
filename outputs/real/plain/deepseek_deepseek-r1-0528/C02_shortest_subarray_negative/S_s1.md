To solve this problem, we need to find the shortest consecutive streak of days where the total distance run is at least K meters. The solution involves efficiently processing the list of daily distances to determine the minimal length of such a streak or return -1 if no such streak exists.

### Approach
1. **Problem Analysis**: The problem requires finding the smallest window (consecutive days) in an array where the sum of elements in the window is at least K. Given the constraints (n up to 200,000), a brute-force approach checking all possible subarrays would be too slow (O(n^2)), so we need an optimized solution.
2. **Sliding Window Technique**: We use a sliding window approach to maintain a current window of days. The window expands by including the next day's distance and contracts from the left when the sum of the current window meets or exceeds K. This technique efficiently processes each element in linear time (O(n)).
3. **Initialization**: Start with two pointers, `left` and `right`, both initialized to 0. The `current_sum` variable keeps track of the sum of the current window, and `min_length` stores the minimal window length found.
4. **Expanding the Window**: Iterate over each day with the `right` pointer, adding the day's distance to `current_sum`.
5. **Contracting the Window**: Whenever `current_sum` meets or exceeds K, update `min_length` to the minimum of its current value and the current window size (`right - left + 1`). Then, subtract the distance at the `left` pointer from `current_sum` and move the `left` pointer rightwards to shrink the window.
6. **Result Handling**: After processing all days, if `min_length` remains unchanged (indicating no valid streak was found), return -1. Otherwise, return `min_length`.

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
    min_length = float('inf')
    
    for right in range(n):
        current_sum += a[right]
        while current_sum >= K:
            min_length = min(min_length, right - left + 1)
            current_sum -= a[left]
            left += 1
    
    print(min_length if min_length != float('inf') else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of days) and `K` (target distance). The subsequent values represent the daily distances.
2. **Sliding Window Initialization**: The `left` pointer starts at 0, `current_sum` is initialized to 0, and `min_length` is set to infinity to represent the initial absence of a valid window.
3. **Processing Each Day**: For each day (handled by the `right` pointer), the day's distance is added to `current_sum`.
4. **Checking Window Sum**: If `current_sum` meets or exceeds K, the window size (`right - left + 1`) is compared with `min_length` to keep track of the smallest valid window. The window is then shrunk from the left by subtracting the leftmost day's distance and moving the `left` pointer rightwards.
5. **Output Result**: After processing all days, if a valid window was found (`min_length` is not infinity), its length is printed; otherwise, -1 is printed.

This approach efficiently processes the list in O(n) time, making it suitable for large input sizes. The sliding window ensures each element is processed at most twice (once when added and once when removed), optimizing the solution.