To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array of non-negative integers where the sum of the subarray elements is at most a given value K. The solution efficiently processes the array using a sliding window technique to ensure optimal performance, especially given the constraints.

### Approach
1. **Problem Analysis**: The problem requires counting all contiguous subarrays (non-empty) in an array where the sum of elements in each subarray is less than or equal to K. Given that the array consists of non-negative integers, we can leverage the properties of such arrays to optimize our solution.
2. **Sliding Window Technique**: We use a sliding window approach to maintain a current window of elements whose sum is at most K. The window is defined by two pointers, `left` and `right`, which represent the start and end of the current window, respectively.
3. **Window Expansion**: For each element at position `right`, we expand the window by including the element and update the current sum.
4. **Window Contraction**: If the current sum exceeds K, we move the `left` pointer to the right, subtracting elements from the current sum until the sum is within the allowed limit (i.e., ≤ K).
5. **Counting Valid Subarrays**: For each valid window `[left, right]`, the number of valid subarrays ending at `right` is `(right - left + 1)`. This is because any subarray starting from `left` to `right` and ending at `right` will have a sum ≤ K due to the non-negative property of the array elements.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    total_count = 0
    current_sum = 0
    left = 0
    for right in range(n):
        current_sum += a[right]
        while current_sum > K and left <= right:
            current_sum -= a[left]
            left += 1
        total_count += (right - left + 1)
    
    print(total_count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of elements) and `K` (the maximum allowed sum). The subsequent values form the array `a`.
2. **Initialization**: We initialize `total_count` to accumulate the count of valid subarrays, `current_sum` to track the sum of the current window, and `left` to mark the start of the current window.
3. **Sliding Window Processing**:
   - **Expansion**: For each element at `right`, we add its value to `current_sum`.
   - **Contraction**: If `current_sum` exceeds `K`, we move the `left` pointer rightwards, subtracting elements from `current_sum` until the sum is ≤ K.
4. **Counting Subarrays**: For each valid window `[left, right]`, the number of valid subarrays ending at `right` is `(right - left + 1)`, which is added to `total_count`.
5. **Output**: After processing all elements, `total_count` holds the answer, which is printed.

This approach efficiently processes the array in O(n) time with O(1) additional space, making it optimal for large input sizes. The sliding window technique ensures that each element is processed at most twice (once when added and once when removed), maintaining linear time complexity.