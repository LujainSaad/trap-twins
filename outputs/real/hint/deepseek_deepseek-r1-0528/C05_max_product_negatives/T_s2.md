To solve this problem, we need to find the maximum product of two distinct elements from a given list of integers. The solution must efficiently handle both positive and negative numbers, as the product of two negative numbers can result in a large positive value, which might be the maximum product.

### Approach
1. **Problem Analysis**: The problem requires selecting two distinct elements from an array such that their product is maximized. The challenge is to consider both positive and negative numbers, especially since the product of two large negative numbers can be positive and potentially the largest product.
2. **Key Insight**: The maximum product can be obtained either by multiplying the two largest numbers (which could be positive or negative) or by multiplying the two smallest numbers (which, if both are negative, their product is positive). Therefore, we need to track both the two largest and the two smallest numbers in the array.
3. **Algorithm Selection**: 
   - **Tracking Extremes**: We traverse the array once to find the two largest (max1 and max2) and the two smallest (min1 and min2) numbers. This approach is efficient with a time complexity of O(n), which is optimal for large arrays (n ≤ 2·10^5).
   - **Calculate Candidates**: Compute two candidate products: one from the two largest numbers (max1 * max2) and another from the two smallest numbers (min1 * min2). The maximum of these two products is our answer.
4. **Complexity Analysis**: The algorithm runs in linear time O(n) since it processes each element exactly once. The space complexity is O(1) as we only store four variables (max1, max2, min1, min2) regardless of the input size.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    max1 = -10**18 - 1
    max2 = -10**18 - 1
    min1 = 10**18 + 1
    min2 = 10**18 + 1
    
    for num in arr:
        if num > max1:
            max2 = max1
            max1 = num
        elif num > max2:
            max2 = num
            
        if num < min1:
            min2 = min1
            min1 = num
        elif num < min2:
            min2 = num
            
    candidate1 = max1 * max2
    candidate2 = min1 * min2
    ans = max(candidate1, candidate2)
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: We initialize `max1` and `max2` to a very small value (below the minimum possible input) and `min1` and `min2` to a very large value (above the maximum possible input). This ensures any input values will update these variables correctly.
2. **Traversal**: For each number in the array:
   - **Update Maximums**: If the current number is greater than `max1`, we update `max2` to the old `max1` and `max1` to the current number. If it's only greater than `max2`, we update `max2` to the current number.
   - **Update Minimums**: Similarly, if the current number is smaller than `min1`, we update `min2` to the old `min1` and `min1` to the current number. If it's only smaller than `min2`, we update `min2` to the current number.
3. **Calculate Candidates**: After processing all elements, we compute two candidate products: `candidate1` from the two largest numbers and `candidate2` from the two smallest numbers.
4. **Result**: The result is the maximum of `candidate1` and `candidate2`, which is printed as the solution.

This approach efficiently handles all possible cases, including arrays with both positive and negative numbers, by leveraging a single pass through the array to track the necessary extremes.