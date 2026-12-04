
To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array where the sum of elements in each subarray is at most a given value \( K \). The solution efficiently processes the array using a sliding window technique to handle the constraints optimally.

### Approach
1. **Problem Analysis**: The task involves processing an array of non-negative integers to find all contiguous subarrays whose sum does not exceed \( K \). Given the constraints (array size up to \( 2 \times 10^5 \)), a brute-force approach checking all possible subarrays would be infeasible due to \( O(n^2) \) complexity.
2. **Sliding Window Technique**: We use a sliding window approach to maintain a window of elements from the array such that the sum of elements within the window is always \( \leq K \). The window is defined by two pointers, `left` and `right`, which represent the start and end of the current window.
3. **Window Adjustment**: For each element at position `right`, we expand the window by including the element. If the sum of the current window exceeds \( K \), we move the `left` pointer to the right until the sum is back within the limit. This adjustment ensures that all subarrays ending at `right` and starting from `left` to `right` have sums \( \leq K \).
4. **Counting Valid Subarrays**: For each valid window `[left, right]`, the number of valid subarrays ending at `right` is `right - left + 1`. This count is accumulated to get the total number of valid subarrays.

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
    count = 0
    for right in range(n):
        current_sum += a[right]
        while current_sum > K and left <= right:
            current_sum -= a[left]
            left += 1
        count += (right - left + 1)
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (maximum allowed sum). The subsequent values form the array \( a \).
2. **Initialization**: We initialize `left` (start of the window), `current_sum` (sum of elements in the current window), and `count` (total valid subarrays) to zero.
3. **Sliding Window Processing**:
   - **Expanding the Window**: For each element at `right`, we add its value to `current_sum`.
   - **Shrinking the Window**: If `current_sum` exceeds \( K \), we move the `left` pointer to the right, subtracting elements from `current_sum` until the sum is \( \leq K \) or the window becomes empty.
4. **Counting Subarrays**: For each valid window `[left, right]`, the number of valid subarrays ending at `right` is `right - left + 1`, which is added to `count`.
5. **Output**: After processing all elements, `count` holds the total number of valid subarrays, which is printed as the result.

This approach efficiently processes the array in \( O(n) \) time, making it suitable for large input sizes. The sliding window ensures each element is processed at most twice (once when added and once when removed), optimizing the solution.