
Yes, this problem matches a well-known problem called **"Count Subarrays with Sum at Most K"** (also known as "Subarray Sum Less Than or Equal to K"). It's a standard sliding window problem for arrays with non-negative elements.

### Key Characteristics of the Well-Known Problem:
1. **Input**: An array of non-negative integers and a target value \( K \).
2. **Objective**: Count all contiguous subarrays where the sum of elements is \( \leq K \).
3. **Constraints**: Efficient solution required for large \( n \) (typically \( O(n) \) or \( O(n \log n) \)).
4. **Approach**: Use a sliding window (two pointers) to efficiently traverse the array while maintaining a window \([l, r]\) where the sum is \( \leq K \). For each valid window, the number of new valid subarrays ending at \( r \) is \( r - l + 1 \).

### Differences in This Version:
1. **Input Constraints**:
   - The well-known problem often allows negative numbers, which requires a prefix-sum + binary search approach (e.g., using a Fenwick tree or balanced BST). However, **this version specifies non-negative integers**, simplifying the solution to a sliding window.
   
2. **Edge Case Handling**:
   - The well-known problem might not explicitly handle \( K = 0 \), but **this version includes \( K = 0 \) and \( a_i = 0 \)**. The provided solution naturally handles this by counting zero-sum subarrays when \( K \geq 0 \).

3. **Problem Statement Focus**:
   - Some variants of the well-known problem ask for sums "less than \( K \)" (strict inequality), but **this version uses "at most \( K \)"** (i.e., \( \leq K \)), which is directly implemented in the sliding window condition.

### Solution Code:
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    left = 0
    total_count = 0
    current_sum = 0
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

### Explanation:
- **Sliding Window**: The algorithm uses two pointers (`left` and `right`) to maintain a window where the sum of elements is \( \leq K \).
- **Window Expansion**: For each `right`, it expands the window by adding `a[right]`.
- **Window Shrinking**: If the sum exceeds \( K \), it moves `left` rightwards until the sum is \( \leq K \).
- **Counting Subarrays**: For each valid window \([left, right]\), the number of valid subarrays ending at `right` is `right - left + 1`.
- **Efficiency**: Runs in \( O(n) \) time since each element is processed at most twice (once by `right` and once by `left`).

This solution efficiently handles the constraints and leverages the non-negative property of the array for optimal performance.