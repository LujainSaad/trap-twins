To solve this problem, we need to find the shortest consecutive streak (subarray) of days where the total distance run by the runner is at least K meters. If no such streak exists, we should return -1. The solution efficiently processes the input using a sliding window technique to handle the constraints optimally.

### Approach
1. **Problem Analysis**: The problem requires finding the minimal length of a contiguous subarray in an array of positive integers where the sum of elements in the subarray is at least K. Given the constraints (n ≤ 2·10^5), a brute-force approach checking all possible subarrays would be too slow (O(n^2)), so we use a sliding window technique for an O(n) solution.
2. **Sliding Window Technique**: We maintain a window defined by two pointers, `left` and `right`. The `right` pointer expands the window by including new elements, while the `left` pointer contracts the window from the left when the sum of the current window meets or exceeds K. This ensures we efficiently check all possible valid subarrays.
3. **Algorithm**:
   - Initialize `left` to 0, `current_sum` to 0, and `min_length` to a large value (indicating no valid streak found yet).
   - Iterate over the array with the `right` pointer:
     - Add the current element to `current_sum`.
     - While `current_sum` is at least K, update `min_length` with the current window length (`right - left + 1`), subtract the element at `left` from `current_sum`, and move `left` forward to shrink the window.
   - After processing, if `min_length` remains unchanged (indicating no valid streak), output -1; otherwise, output `min_length`.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    left = 0
    current_sum = 0
    min_length = float('inf')
    
    for right in range(n):
        current_sum += arr[right]
        while current_sum >= K:
            min_length = min(min_length, right - left + 1)
            current_sum -= arr[left]
            left += 1
            
    print(min_length if min_length != float('inf') else -1)

if __name__ == "__main__":
    main()
```

### Explanation
- **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
- **Initialization**: `left` starts at 0, `current_sum` is initialized to 0, and `min_length` is set to infinity to represent the absence of any valid streak initially.
- **Sliding Window**:
  - **Expanding the Window**: The `right` pointer iterates through each element, adding its value to `current_sum`.
  - **Contracting the Window**: Whenever `current_sum` meets or exceeds K, the window length (`right - left + 1`) is compared to `min_length` to update the minimal valid streak length. The leftmost element is then subtracted from `current_sum`, and `left` is incremented to shrink the window.
- **Output**: After processing all elements, if `min_length` remains infinity, output -1; otherwise, output the minimal streak length found.

This approach efficiently processes the array in O(n) time with O(1) additional space, making it optimal for large inputs.