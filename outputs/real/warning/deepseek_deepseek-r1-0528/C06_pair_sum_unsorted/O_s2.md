To solve this problem, we need to count the number of pairs of indices (i, j) in a sorted array such that i < j and the sum of the elements at these indices equals a given target value K. The array is provided in non-decreasing order, which allows us to use an efficient two-pointer approach to solve the problem in linear time.

### Approach
1. **Initialization**: Read the input values for the size of the array (n), the target sum (K), and the array elements.
2. **Two-Pointer Technique**: Initialize two pointers, `left` starting at the beginning of the array and `right` starting at the end.
3. **Traverse the Array**: While the `left` pointer is less than the `right` pointer:
   - **Check Sum**: Calculate the sum of the elements at the current pointers.
     - If the sum equals K:
       - **Same Elements**: If the elements at both pointers are the same, all elements between the pointers form valid pairs. The number of pairs is calculated using the combination formula for choosing 2 elements from the segment length (n_seg choose 2).
       - **Different Elements**: Count the number of duplicate elements for both the left and right values. Multiply these counts to get the number of valid pairs and add this to the total count. Move the pointers past the duplicate elements.
     - If the sum is less than K, move the `left` pointer forward to increase the sum.
     - If the sum is greater than K, move the `right` pointer backward to decrease the sum.
4. **Output the Result**: Print the total count of valid pairs after processing the entire array.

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
        total = a[left] + a[right]
        if total == K:
            if a[left] == a[right]:
                n_seg = right - left + 1
                count += n_seg * (n_seg - 1) // 2
                break
            else:
                count_left = 1
                t = left
                while t + 1 <= right and a[t + 1] == a[left]:
                    t += 1
                    count_left += 1
                    
                count_right = 1
                t2 = right
                while t2 - 1 >= left and a[t2 - 1] == a[right]:
                    t2 -= 1
                    count_right += 1
                    
                count += count_left * count_right
                left = t + 1
                right = t2 - 1
        elif total < K:
            left += 1
        else:
            right -= 1
            
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the size of the array (n) and the target sum (K). The subsequent values form the sorted array.
2. **Two-Pointer Initialization**: The `left` pointer starts at the beginning of the array (index 0), and the `right` pointer starts at the end (index n-1).
3. **Processing Pairs**:
   - **Sum Equals K**: When the sum of elements at `left` and `right` equals K:
     - **Same Elements**: If the elements are the same, all elements between `left` and `right` are the same. The number of valid pairs is the combination of any two elements in this segment, calculated as `n_seg * (n_seg - 1) // 2`.
     - **Different Elements**: Count the duplicates of the left and right elements. The number of valid pairs is the product of these counts. The pointers are then moved past these duplicates.
   - **Sum Less Than K**: Move the `left` pointer forward to increase the sum.
   - **Sum Greater Than K**: Move the `right` pointer backward to decrease the sum.
4. **Output**: The total count of valid pairs is printed after processing the entire array.

This approach efficiently counts all valid pairs in O(n) time by leveraging the sorted nature of the array and the two-pointer technique, making it optimal for large input sizes.