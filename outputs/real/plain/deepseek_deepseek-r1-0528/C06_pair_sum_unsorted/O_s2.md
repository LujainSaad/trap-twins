To solve this problem, we need to count the number of pairs of indices (i, j) in a sorted array such that i < j and the sum of the elements at these indices equals a given target K. The array is provided in non-decreasing order, which allows us to use an efficient two-pointer approach.

### Approach
1. **Problem Analysis**: The problem requires counting pairs (i, j) where i < j and `a[i] + a[j] = K`. Given that the array is sorted, we can leverage the two-pointer technique to efficiently find these pairs without resorting to a brute-force O(n^2) solution.
2. **Intuition**: By placing one pointer at the start (left) and another at the end (right) of the array, we can adjust the pointers based on whether the current sum of the elements at these pointers is less than, greater than, or equal to K. This adjustment helps in efficiently narrowing down the search space.
3. **Handling Duplicates**: When the elements at the left and right pointers sum to K, we need to account for duplicate elements. If the elements are the same, the number of valid pairs is the combination of all elements between the pointers taken two at a time. If the elements are different, we count the number of duplicates for both elements and multiply these counts to get the total valid pairs.
4. **Algorithm Selection**: The two-pointer approach is chosen for its O(n) time complexity, which is optimal for large input sizes (up to 2*10^5 elements). The algorithm processes each element at most once, making it efficient.
5. **Complexity Analysis**: The algorithm runs in O(n) time since each element is processed once by the pointers. The space complexity is O(1) as no additional space is used apart from a few variables.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    left = 0
    right = n - 1
    count = 0

    while left < right:
        current_sum = a[left] + a[right]
        if current_sum == K:
            if a[left] == a[right]:
                n_same = right - left + 1
                count += n_same * (n_same - 1) // 2
                break
            else:
                count_left = 1
                temp_left = left + 1
                while temp_left < right and a[temp_left] == a[left]:
                    count_left += 1
                    temp_left += 1
                count_right = 1
                temp_right = right - 1
                while temp_right > left and a[temp_right] == a[right]:
                    count_right += 1
                    temp_right -= 1
                count += count_left * count_right
                left = temp_left
                right = temp_right
        elif current_sum < K:
            left += 1
        else:
            right -= 1

    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which includes the number of elements `n`, the target sum `K`, and the sorted array `a`.
2. **Initialization**: Two pointers, `left` (starting at the beginning of the array) and `right` (starting at the end), are initialized along with a `count` variable to keep track of valid pairs.
3. **Two-Pointer Technique**: 
   - **Sum Calculation**: For each iteration, the sum of elements at `left` and `right` is computed.
   - **Sum Equals K**: 
     - If the elements at `left` and `right` are the same, all elements between them are identical. The number of valid pairs is calculated using the combination formula `n_same * (n_same - 1) // 2`.
     - If the elements are different, the number of duplicates for both elements is counted. The total valid pairs is the product of these counts.
   - **Sum Less Than K**: The `left` pointer is incremented to increase the current sum.
   - **Sum Greater Than K**: The `right` pointer is decremented to decrease the current sum.
4. **Output**: The total count of valid pairs is printed.

This approach efficiently handles the problem by leveraging the sorted nature of the array and the two-pointer technique, ensuring optimal performance even for large input sizes.