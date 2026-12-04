To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array where the sum of the subarray elements is at most a given value \( K \). The array consists of non-negative integers, which allows us to use an efficient sliding window (two pointers) approach.

### Approach
1. **Problem Analysis**: The task involves processing an array of non-negative integers to find all contiguous subarrays whose sum is less than or equal to \( K \). The challenge is to do this efficiently given the constraints (array size up to \( 2 \times 10^5 \) and \( K \) up to \( 10^9 \)).
2. **Intuition**: Since the array elements are non-negative, the sum of any subarray starting at a given index will only increase as we extend the subarray to the right. This property allows us to use a sliding window technique where we maintain a window \([left, right]\) such that the sum of elements in the window is at most \( K \). For each right pointer, we adjust the left pointer to ensure the window sum remains valid.
3. **Algorithm Selection**: We use two pointers, `left` and `right`, to represent the current window. The `right` pointer expands the window by including new elements, while the `left` pointer contracts the window from the left whenever the sum exceeds \( K \). For each valid window \([left, right]\), the number of valid subarrays ending at `right` is \( \text{right} - \text{left} + 1 \).
4. **Complexity Analysis**: The algorithm processes each element exactly once with both pointers moving from left to right, resulting in an \( O(n) \) time complexity, which is optimal for the given constraints.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    left = 0
    current_sum = 0
    count = 0
    
    for right in range(n):
        current_sum += arr[right]
        while current_sum > K and left <= right:
            current_sum -= arr[left]
            left += 1
        count += (right - left + 1)
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (the maximum allowed sum). The subsequent values form the array.
2. **Initialization**: We initialize `left` to 0 (start of the window), `current_sum` to 0 (sum of the current window), and `count` to 0 (to accumulate the number of valid subarrays).
3. **Sliding Window Technique**:
   - **Expanding the Window**: For each `right` pointer (from 0 to \( n-1 \)), we add the current element to `current_sum`.
   - **Shrinking the Window**: If `current_sum` exceeds \( K \), we move the `left` pointer to the right, subtracting elements from `current_sum` until the sum is within \( K \) again.
4. **Counting Valid Subarrays**: For each valid window \([left, right]\), the number of valid subarrays ending at `right` is \( \text{right} - \text{left} + 1 \). This count is added to the total.
5. **Output**: The total count of valid subarrays is printed after processing the entire array.

This approach efficiently counts all valid subarrays in linear time, leveraging the non-negative property of the array elements to optimize the sliding window operations.