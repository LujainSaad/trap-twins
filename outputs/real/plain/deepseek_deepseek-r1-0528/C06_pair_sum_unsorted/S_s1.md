To solve this problem, we need to count the number of distinct pairs of weights in a sorted list such that their sum equals exactly K grams. The weights are provided in non-decreasing order, and we must efficiently compute the pairs without resorting to a brute-force approach due to the large input size constraints.

### Approach
1. **Problem Analysis**: The problem requires finding all pairs of distinct indices (i, j) where i < j and the sum of the weights at these indices equals K. Given the constraints (n ≤ 2·10^5), a brute-force O(n^2) solution is infeasible.
2. **Two Pointers Technique**: Leverage the sorted nature of the input array. Initialize two pointers, `left` at the start and `right` at the end of the array. Adjust these pointers based on whether the current sum is less than, greater than, or equal to K:
   - If the sum is less than K, move the `left` pointer rightwards to increase the sum.
   - If the sum is greater than K, move the `right` pointer leftwards to decrease the sum.
   - If the sum equals K, handle duplicates efficiently:
     - When the values at `left` and `right` are the same, all elements between them form valid pairs. The number of pairs is calculated using the combination formula for choosing 2 elements from the block length.
     - When the values differ, count the duplicates of the left and right values separately and multiply these counts to get the number of valid pairs. Then, skip all duplicates for both values by moving the pointers to the next distinct elements.
3. **Complexity Analysis**: The algorithm processes each element at most once, leading to an O(n) time complexity, which is optimal for the given constraints.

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
    count = 0
    
    while left < right:
        total = a[left] + a[right]
        if total < K:
            left += 1
        elif total > K:
            right -= 1
        else:
            if a[left] == a[right]:
                num_dup = right - left + 1
                count += num_dup * (num_dup - 1) // 2
                break
            else:
                count_left = 1
                i = left + 1
                while i <= right and a[i] == a[left]:
                    count_left += 1
                    i += 1
                    
                count_right = 1
                j = right - 1
                while j >= left and a[j] == a[right]:
                    count_right += 1
                    j -= 1
                    
                count += count_left * count_right
                left = i
                right = j
                
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of weights) and `K` (target sum). The subsequent values form the sorted list of weights.
2. **Initialization**: Two pointers, `left` (starting at 0) and `right` (starting at `n-1`), are initialized to traverse the array from both ends towards the center.
3. **Traversal and Comparison**:
   - The sum of weights at `left` and `right` is computed.
   - If the sum is less than K, `left` is incremented to consider a larger weight.
   - If the sum is greater than K, `right` is decremented to consider a smaller weight.
   - If the sum equals K:
     - **Equal Values**: If the weights at `left` and `right` are equal, all elements between them contribute to pairs. The count is updated using the combination formula for pairs in a contiguous block.
     - **Different Values**: The counts of duplicates for both weights are multiplied to get the number of valid pairs. Pointers are then moved past these duplicates to avoid reprocessing.
4. **Output**: The total count of valid pairs is printed.

This approach efficiently handles the constraints by leveraging the sorted nature of the array and processing each element at most once, ensuring optimal performance.