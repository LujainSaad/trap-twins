To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array where the sum of the elements in each subarray is at most a given value \( K \). The solution efficiently processes the array using a sliding window technique to explore all possible subarrays while maintaining optimal performance.

### Approach
1. **Problem Analysis**: The problem requires counting all contiguous subarrays (non-empty) in an array of non-negative integers where the sum of elements is less than or equal to \( K \). Given the constraints (array size up to \( 2 \times 10^5 \)), a brute-force approach checking all possible subarrays would be infeasible due to its \( O(n^2) \) complexity.
2. **Sliding Window Technique**: Leverage the fact that the array elements are non-negative. This allows us to use a sliding window approach where we maintain a window \([left, right]\) such that the sum of elements in this window is always \( \leq K \). For each element at position `right`, we expand the window to include this element. If the sum exceeds \( K \), we shrink the window from the left until the sum is \( \leq K \) again.
3. **Counting Valid Subarrays**: For each valid window \([left, right]\), all subarrays ending at `right` and starting from any index in \([left, right]\) are valid. The number of such subarrays is \( \text{right} - \text{left} + 1 \). Accumulating these counts for all positions of `right` gives the total number of valid subarrays.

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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (maximum allowed subarray sum). The subsequent values form the array.
2. **Initialization**: Variables `left` (start of the current window), `current_sum` (sum of elements in the current window), and `count` (total valid subarrays) are initialized to zero.
3. **Sliding Window Processing**:
   - **Expanding the Window**: For each element at position `right`, include it in `current_sum`.
   - **Shrinking the Window**: If `current_sum` exceeds \( K \), move the `left` pointer forward, subtracting elements from `current_sum` until the sum is \( \leq K \) or the window becomes empty.
   - **Counting Valid Subarrays**: For each valid window \([left, right]\), the number of valid subarrays ending at `right` is \( \text{right} - \text{left} + 1 \). This count is added to the total.
4. **Output Result**: After processing all elements, the total count of valid subarrays is printed.

This approach efficiently processes the array in \( O(n) \) time with \( O(1) \) additional space, making it suitable for large input sizes. The sliding window ensures that each element is processed at most twice (once when added and once when removed), maintaining optimal performance.