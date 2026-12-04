To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array where the sum of the elements in each subarray is at most a given value K. The solution efficiently processes the array using a sliding window technique, leveraging the fact that the array contains non-negative integers.

### Approach
1. **Sliding Window Technique**: The approach involves maintaining a sliding window that represents the current subarray being considered. The window is defined by two pointers, `left` and `right`, which traverse the array.
2. **Expand the Window**: The `right` pointer expands the window by including the next element in the array, increasing the current sum of the window.
3. **Shrink the Window**: If the current sum exceeds K, the `left` pointer moves forward to exclude elements from the beginning of the window, thereby reducing the current sum until it is at most K.
4. **Count Valid Subarrays**: For each valid window `[left, right]`, all subarrays ending at `right` and starting from any index between `left` and `right` are valid. The number of such subarrays is `right - left + 1`.
5. **Efficiency**: The algorithm processes each element exactly once with each pointer moving forward, resulting in an O(n) time complexity, which is optimal for the given constraints.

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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of elements) and `K` (maximum allowed sum). The subsequent values form the array `a`.
2. **Initialization**: The `left` pointer starts at 0, `current_sum` is initialized to 0 to keep track of the sum of the current window, and `count` is initialized to 0 to accumulate the number of valid subarrays.
3. **Sliding Window Processing**:
   - **Expanding the Window**: For each `right` pointer (from 0 to n-1), the current element is added to `current_sum`.
   - **Shrinking the Window**: If `current_sum` exceeds K, the `left` pointer is moved forward to exclude elements from the start of the window, reducing `current_sum` until it is at most K.
   - **Counting Valid Subarrays**: For each valid window `[left, right]`, the number of valid subarrays ending at `right` is `right - left + 1`, which is added to `count`.
4. **Output**: The total count of valid subarrays is printed after processing the entire array.

This approach efficiently counts all valid subarrays by dynamically adjusting the window to maintain the sum constraint, ensuring optimal performance even for large input sizes.