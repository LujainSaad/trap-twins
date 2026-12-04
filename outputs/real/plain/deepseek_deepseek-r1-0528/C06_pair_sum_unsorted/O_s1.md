
To solve this problem, we need to count the number of pairs of indices (i, j) in a non-decreasing array such that i < j and the sum of the elements at these indices equals a given target K. The solution efficiently handles large input sizes by leveraging a two-pointer technique, which is optimal for sorted arrays.

### Approach
1. **Problem Analysis**: The problem involves counting pairs in a sorted array where the sum of two distinct elements equals a target value K. The array is sorted in non-decreasing order, which allows us to use the two-pointer approach for efficient computation.
2. **Intuition**: By using two pointers (one starting at the beginning and the other at the end of the array), we can adjust the pointers based on whether the current sum is less than, greater than, or equal to K. This approach ensures that we efficiently traverse the array in linear time.
3. **Algorithm Selection**:
   - **Two Pointers**: Initialize `left` at the start and `right` at the end of the array.
   - **Sum Comparison**: 
     - If the sum of elements at `left` and `right` is less than K, move `left` forward to increase the sum.
     - If the sum is greater than K, move `right` backward to decrease the sum.
     - If the sum equals K, count the valid pairs:
       - If the elements at `left` and `right` are the same, all elements between them are identical. The number of pairs is calculated using the combination formula \( \frac{m \times (m - 1)}{2} \), where \( m \) is the count of these elements.
       - If the elements are different, count the duplicates of the left and right elements separately and multiply these counts to get the number of valid pairs. Then, move the pointers past these duplicates.
4. **Complexity Analysis**: The algorithm processes each element at most once, resulting in an O(n) time complexity, which is optimal for the given constraints (n ≤ 2·10^5). The space complexity is O(1) as no additional space is used apart from a few variables.

### Solution Code
```python
import sys

def main():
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
                m = right - left + 1
                count += m * (m - 1) // 2
                break
            else:
                count_left = 1
                temp_left = left + 1
                while temp_left <= right and a[temp_left] == a[left]:
                    count_left += 1
                    temp_left += 1
                    
                count_right = 1
                temp_right = right - 1
                while temp_right >= left and a[temp_right] == a[right]:
                    count_right += 1
                    temp_right -= 1
                    
                count += count_left * count_right
                left = temp_left
                right = temp_right
                
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the array size `n` and the target sum `K`. The subsequent values form the sorted array.
2. **Two Pointers Initialization**: The `left` pointer starts at the beginning of the array, and the `right` pointer starts at the end.
3. **Loop Until Pointers Meet**: While `left` is less than `right`:
   - **Sum Calculation**: Compute the sum of elements at `left` and `right`.
   - **Adjust Pointers Based on Sum**:
     - If the sum is less than K, move `left` forward to increase the sum.
     - If the sum is greater than K, move `right` backward to decrease the sum.
     - If the sum equals K:
       - **Same Elements**: If elements at `left` and `right` are the same, all elements between them are identical. The number of pairs is \( \frac{m \times (m - 1)}{2} \), where \( m \) is the count of these elements. The loop breaks as all pairs in this segment are counted.
       - **Different Elements**: Count duplicates of the left and right elements separately. Multiply these counts to get the number of valid pairs. Move the pointers past these duplicates to the next distinct elements.
4. **Output Result**: The total count of valid pairs is printed.

This approach efficiently handles the problem by leveraging the sorted nature of the array and ensures optimal performance even for large inputs.