To solve this problem, we need to count the number of distinct pairs of weights in a sorted list such that their sum equals exactly K grams. The weights are provided in non-decreasing order, and we must efficiently handle large input sizes.

### Approach
1. **Problem Analysis**: The task involves finding pairs of distinct indices (i, j) where i < j and the sum of the weights at these indices equals K. Given the constraints (n ≤ 2·10^5), a brute-force approach checking all pairs is infeasible. Instead, we leverage the sorted nature of the list to use a two-pointer technique for efficiency.
2. **Two-Pointer Technique**: 
   - Initialize two pointers, `left` at the start (0) and `right` at the end (n-1) of the list.
   - While `left` is less than `right`:
     - Calculate the sum of the weights at `left` and `right`.
     - If the sum is less than K, move `left` rightwards to increase the sum.
     - If the sum is greater than K, move `right` leftwards to decrease the sum.
     - If the sum equals K:
       - If the weights at `left` and `right` are different, count all duplicates of `a[left]` and `a[right]` and multiply these counts to get the number of valid pairs. Then, move both pointers past these duplicates.
       - If the weights are the same, all elements between `left` and `right` are identical. The number of pairs is the combination formula C(count, 2), where count is the number of elements from `left` to `right`. After counting, break out of the loop as all possible pairs have been considered.
3. **Complexity Analysis**: The two-pointer approach ensures each element is processed at most once, leading to an O(n) time complexity, which is optimal for the given constraints. The space complexity is O(1) as no additional space is used apart from the input list.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    left = 0
    right = n - 1
    ans = 0
    
    while left < right:
        s = a[left] + a[right]
        if s < K:
            left += 1
        elif s > K:
            right -= 1
        else:
            if a[left] != a[right]:
                count_left = 1
                while left + 1 < right and a[left] == a[left + 1]:
                    count_left += 1
                    left += 1
                count_right = 1
                while right - 1 > left and a[right] == a[right - 1]:
                    count_right += 1
                    right -= 1
                ans += count_left * count_right
                left += 1
                right -= 1
            else:
                cnt = right - left + 1
                ans += cnt * (cnt - 1) // 2
                break
                
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the large possible size. The first two values are `n` (number of weights) and `K` (target sum). The subsequent values form the list of weights.
2. **Initialization**: Pointers `left` and `right` are initialized to the start and end of the list, respectively. The variable `ans` accumulates the count of valid pairs.
3. **Two-Pointer Loop**:
   - **Sum Calculation**: For each iteration, the sum of weights at `left` and `right` is computed.
   - **Adjusting Pointers**: If the sum is less than K, `left` is incremented to consider a larger weight. If the sum exceeds K, `right` is decremented to consider a smaller weight.
   - **Handling Valid Pairs**:
     - **Distinct Weights**: When the weights at `left` and `right` differ, duplicates of each are counted. The product of these counts gives the number of pairs summing to K. Pointers are then moved past the duplicates.
     - **Identical Weights**: If all remaining weights from `left` to `right` are identical, the number of pairs is computed using combinations (n choose 2) and the loop terminates early.
4. **Output**: The total count of valid pairs (`ans`) is printed.

This approach efficiently handles the constraints by leveraging the sorted nature of the input and minimizing unnecessary computations through the two-pointer technique.