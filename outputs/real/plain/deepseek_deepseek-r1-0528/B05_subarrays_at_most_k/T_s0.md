To solve this problem, we need to count the number of non-empty contiguous subarrays in a given array of non-negative integers where the sum of the subarray elements is at most a given value \( K \). The solution must efficiently handle large input sizes (up to \( 2 \times 10^5 \) elements) without resorting to a brute-force approach, which would be computationally infeasible.

### Approach
1. **Problem Analysis**: The problem requires counting all contiguous subarrays (subarrays where elements are consecutive) whose sum is less than or equal to \( K \). Given the constraints, a brute-force approach checking all possible subarrays would result in \( O(n^2) \) time complexity, which is inefficient for large \( n \).

2. **Key Insight**: Since the array consists of non-negative integers, the sum of any subarray starting at a fixed left index and extending to the right will only increase as more elements are included. This property allows us to use a sliding window (two-pointer) technique to efficiently traverse the array.

3. **Sliding Window Technique**:
   - **Initialization**: Start with two pointers, `left` and `right`, both initialized to 0. Maintain a running sum `current_sum` of the subarray between `left` and `right`.
   - **Expanding the Window**: For each `right` pointer (from 0 to \( n-1 \)), add the element at `right` to `current_sum`.
   - **Shrinking the Window**: If `current_sum` exceeds \( K \), move the `left` pointer to the right, subtracting elements from `current_sum` until the sum is within the limit \( K \) or the window becomes empty.
   - **Counting Valid Subarrays**: For each valid window `[left, right]`, the number of valid subarrays ending at `right` is `right - left + 1`. This is because any subarray starting from `left` to `right` and ending at `right` will have a sum \(\leq K\) (due to the non-negative property).

4. **Complexity Analysis**: The algorithm processes each element exactly once with the `right` pointer, and each element is subtracted at most once when the `left` pointer moves. Thus, the time complexity is \( O(n) \), which is optimal for the given constraints.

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
    total_subarrays = 0
    
    for right in range(n):
        current_sum += a[right]
        while current_sum > K and left <= right:
            current_sum -= a[left]
            left += 1
        total_subarrays += (right - left + 1)
    
    print(total_subarrays)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (maximum allowed sum). The subsequent values form the array \( a \).
2. **Sliding Window Initialization**: The `left` pointer starts at 0, and `current_sum` is initialized to 0. `total_subarrays` will accumulate the count of valid subarrays.
3. **Traversing the Array**: The `right` pointer iterates through each element:
   - **Adding Elements**: The current element is added to `current_sum`.
   - **Adjusting Window**: If `current_sum` exceeds \( K \), the `left` pointer is moved rightwards, subtracting elements from `current_sum` until the sum is \(\leq K\) or the window is empty.
   - **Counting Subarrays**: For each valid window `[left, right]`, the number of valid subarrays ending at `right` is `right - left + 1`, which is added to `total_subarrays`.
4. **Output Result**: After processing all elements, the total count of valid subarrays is printed.

This approach efficiently counts all valid subarrays in linear time, leveraging the properties of non-negative arrays and the sliding window technique to avoid unnecessary recomputation.