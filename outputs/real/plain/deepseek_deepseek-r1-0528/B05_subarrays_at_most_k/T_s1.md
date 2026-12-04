To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array where the sum of the elements in each subarray is at most a given value \( K \). The solution should efficiently handle large input sizes, up to \( 2 \times 10^5 \) elements, which necessitates an optimal approach.

### Approach
1. **Problem Analysis**: The problem requires counting all contiguous subarrays (non-empty) in an array of non-negative integers where the sum of elements is less than or equal to \( K \). A brute-force approach checking all possible subarrays would be \( O(n^2) \), which is infeasible for large \( n \).

2. **Intuition**: Leverage the fact that the array contains non-negative integers, which allows the use of a sliding window technique. The sliding window ensures that we efficiently explore all valid subarrays by maintaining a window \([l, r]\) where the sum of elements is at most \( K \).

3. **Algorithm Selection**: 
   - **Sliding Window Technique**: We maintain two pointers, `l` (left) and `r` (right), representing the current window. The right pointer `r` expands the window by including the next element in the array. If the sum of the current window exceeds \( K \), the left pointer `l` moves right to reduce the window size until the sum is within \( K \). For each valid window \([l, r]\), the number of valid subarrays ending at `r` is \( r - l + 1 \).

4. **Complexity Analysis**: The algorithm processes each element exactly once with each pointer moving \( O(n) \) times. Thus, the time complexity is \( O(n) \), which is optimal for the given constraints.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    l = 0
    total = 0
    current_sum = 0
    for r in range(n):
        current_sum += a[r]
        while current_sum > K and l <= r:
            current_sum -= a[l]
            l += 1
        total += (r - l + 1)
    
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (maximum allowed sum). The subsequent values form the array \( a \).

2. **Sliding Window Initialization**: 
   - `l` (left pointer) starts at 0.
   - `total` accumulates the count of valid subarrays.
   - `current_sum` tracks the sum of the current window \([l, r]\).

3. **Processing Each Element**:
   - For each element at position `r`, add its value to `current_sum`.
   - While `current_sum` exceeds \( K \) and `l` is within bounds, subtract the element at `l` from `current_sum` and move `l` right.
   - The number of valid subarrays ending at `r` is \( r - l + 1 \), which is added to `total`.

4. **Output Result**: After processing all elements, `total` holds the count of all valid subarrays, which is printed.

This approach efficiently counts all valid subarrays in linear time, making it suitable for large input sizes. The sliding window technique ensures optimal performance by leveraging the non-negative property of the array elements.