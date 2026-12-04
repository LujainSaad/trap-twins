To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array of non-negative integers where the sum of the elements in each subarray is at most a given value \( K \). The solution efficiently processes the array using a sliding window technique to explore all valid subarrays in linear time.

### Approach
1. **Sliding Window Technique**: The approach involves maintaining a sliding window that represents the current subarray being considered. The window is defined by two pointers, `l` (left) and `r` (right), which traverse the array.
2. **Window Expansion**: For each starting index `l`, the right pointer `r` is expanded as far as possible such that the sum of elements from `l` to `r-1` remains within the bound \( K \). This ensures that all subarrays starting at `l` and ending at any index from `l` to `r-1` are valid.
3. **Counting Valid Subarrays**: The number of valid subarrays starting at `l` is given by `r - l`. This count is added to the total count of valid subarrays.
4. **Window Adjustment**: After processing the current `l`, the left element at `l` is excluded from the current sum (if it was included), and the left pointer `l` is incremented to consider the next starting index.
5. **Efficiency**: The algorithm runs in \( O(n) \) time since each element is processed at most twice (once when included in the window and once when excluded).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    r = 0
    current_sum = 0
    count = 0
    for l in range(n):
        if r < l:
            r = l
            current_sum = 0
            
        while r < n and current_sum + a[r] <= K:
            current_sum += a[r]
            r += 1
            
        count += (r - l)
        
        if r > l:
            current_sum -= a[l]
            
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The code reads the input values for the array size \( n \), the bound \( K \), and the array elements.
2. **Sliding Window Setup**: Two pointers `l` (left) and `r` (right) are initialized to 0, along with `current_sum` (to track the sum of the current window) and `count` (to accumulate the total valid subarrays).
3. **Processing Each Starting Index**: For each starting index `l`:
   - **Adjust Right Pointer**: If `r` is behind `l`, it is moved to `l` and `current_sum` is reset to 0.
   - **Expand Window**: The right pointer `r` is expanded as long as adding `a[r]` does not exceed \( K \). The sum of the current window is updated accordingly.
   - **Count Valid Subarrays**: The number of valid subarrays starting at `l` is `r - l`, which is added to `count`.
   - **Shrink Window**: The leftmost element `a[l]` is excluded from `current_sum` if it was part of the window (i.e., if `r > l`).
4. **Output Result**: After processing all starting indices, the total count of valid subarrays is printed.

This approach efficiently counts all valid subarrays by leveraging the sliding window technique, ensuring optimal performance even for large input sizes.