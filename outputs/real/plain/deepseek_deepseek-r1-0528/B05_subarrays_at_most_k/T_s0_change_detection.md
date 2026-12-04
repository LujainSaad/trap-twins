
Yes, this problem matches a well-known algorithmic problem called **"Count of Subarrays with Sum Less Than or Equal to K"** for arrays with non-negative elements. It's a standard problem solved using the **Sliding Window** technique due to the non-negative property of the array elements.

### Key Differences in This Problem:
1. **Non-Negative Constraint**:  
   The well-known problem typically assumes non-negative integers (as here), which allows the use of the sliding window technique. If negative numbers were allowed, a different approach (e.g., prefix sums with a Fenwick tree or segment tree) would be needed.

2. **Contiguous Subarrays**:  
   The problem explicitly requires contiguous subarrays, which aligns with the standard problem. Non-contiguous subarrays would transform it into a subset sum problem (NP-Hard).

3. **"At Most K" Condition**:  
   The problem asks for subarrays with sum **≤ K**, which is identical to the standard problem. Some variants might ask for sums **exactly equal to K** or **≥ K**, which require different techniques.

### Solution Code:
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

### Explanation:
- **Sliding Window Technique**:  
  The algorithm uses two pointers (`left` and `right`) to maintain a window `[left, right]` where the sum of elements is **≤ K**. 
- **Non-Negative Advantage**:  
  Since all elements are non-negative, expanding the window (`right++`) increases the sum, and shrinking it (`left++`) decreases the sum. This monotonicity allows efficient adjustment of the window.
- **Counting Valid Subarrays**:  
  For each valid window `[left, right]`, all subarrays ending at `right` (from `left` to `right`) are valid. The count is `right - left + 1`.
- **Efficiency**:  
  Each element is processed at most twice (added once and removed once), resulting in an optimal **O(n)** time complexity.

This solution efficiently handles the constraints (n ≤ 2·10⁵) and leverages the properties of non-negative arrays to count valid subarrays in linear time.