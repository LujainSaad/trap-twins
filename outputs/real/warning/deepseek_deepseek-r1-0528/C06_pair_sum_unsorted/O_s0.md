To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices equals a given target K. The array is provided in non-decreasing order, which allows us to use an efficient two-pointer approach.

### Approach
1. **Initialization**: Read the input values for the number of elements `n`, the target sum `K`, and the sorted array of integers.
2. **Two Pointers Technique**: Initialize two pointers, `left` starting at the beginning of the array (index 0) and `right` starting at the end of the array (index `n-1`).
3. **Traverse the Array**: While the `left` pointer is less than the `right` pointer:
   - **Calculate Current Sum**: Compute the sum of the elements at the `left` and `right` pointers.
   - **Check Sum against Target**:
     - If the sum equals `K`, count the number of duplicate elements for both the `left` and `right` positions. If the elements at these positions are the same, calculate the number of pairs in the contiguous segment. Otherwise, multiply the counts of duplicates from both positions and add to the total count.
     - If the sum is less than `K`, move the `left` pointer to the right to increase the sum.
     - If the sum is greater than `K`, move the `right` pointer to the left to decrease the sum.
4. **Output the Result**: After processing all valid pairs, print the total count of such pairs.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    left = 0
    right = n - 1
    count = 0
    
    while left < right:
        s = arr[left] + arr[right]
        if s == K:
            temp_left = left
            while temp_left < n and arr[temp_left] == arr[left]:
                temp_left += 1
            count_left = temp_left - left
            
            temp_right = right
            while temp_right >= 0 and arr[temp_right] == arr[right]:
                temp_right -= 1
            count_right = right - temp_right
            
            if arr[left] == arr[right]:
                total_segment = right - left + 1
                count += total_segment * (total_segment - 1) // 2
            else:
                count += count_left * count_right
                
            left = temp_left
            right = temp_right
            
        elif s < K:
            left += 1
        else:
            right -= 1
            
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of elements) and `K` (target sum). The subsequent values form the sorted array.
2. **Two Pointers Initialization**: The `left` pointer starts at the beginning of the array, and the `right` pointer starts at the end.
3. **Processing Pairs**:
   - **Sum Calculation**: For each pair of elements pointed to by `left` and `right`, their sum is compared to `K`.
   - **Handling Equal Sum**: When the sum equals `K`, the algorithm counts all possible pairs formed by duplicate elements around the `left` and `right` positions. If the elements are the same, it calculates combinations of pairs within the contiguous segment. If different, it multiplies the counts of duplicates from both ends.
   - **Adjusting Pointers**: Depending on whether the current sum is less than or greater than `K`, the `left` or `right` pointer is adjusted to explore other pairs.
4. **Output**: The total count of valid pairs is printed after processing all possible pairs.

This approach efficiently handles the problem using the two-pointer technique, leveraging the sorted nature of the array to minimize unnecessary comparisons and counting duplicates in linear time. The overall complexity is O(n), which is optimal for the given constraints.