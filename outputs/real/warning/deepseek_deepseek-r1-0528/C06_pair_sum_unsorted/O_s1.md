To solve this problem, we need to count the number of pairs of indices (i, j) in a sorted array such that i < j and the sum of the elements at these indices equals a given target K. The array is given in non-decreasing order, which allows us to use an efficient two-pointer approach to solve the problem in linear time.

### Approach
1. **Two-Pointer Technique**: We initialize two pointers, `left` starting at the beginning of the array and `right` starting at the end. 
2. **Sum Comparison**: For each pair of elements pointed to by `left` and `right`, we compute their sum:
   - If the sum is less than K, we move the `left` pointer to the right to increase the sum.
   - If the sum is greater than K, we move the `right` pointer to the left to decrease the sum.
   - If the sum equals K, we then handle duplicates:
     - **Same Elements**: If the elements at `left` and `right` are the same, all elements between `left` and `right` are the same. The number of valid pairs in this segment is given by the combination formula `count * (count - 1) / 2`, where `count` is the number of elements from `left` to `right`.
     - **Distinct Elements**: If the elements are distinct, we count the number of duplicates for the left element and the right element separately. The total pairs for this combination is the product of these counts. We then move both pointers past their respective duplicate segments.
3. **Termination**: The loop terminates when the `left` pointer is no longer less than the `right` pointer.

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
    total = 0
    
    while left < right:
        s = a[left] + a[right]
        if s < K:
            left += 1
        elif s > K:
            right -= 1
        else:
            if a[left] == a[right]:
                count = right - left + 1
                total += count * (count - 1) // 2
                break
            else:
                count_left = 1
                while left + 1 < right and a[left] == a[left + 1]:
                    count_left += 1
                    left += 1
                count_right = 1
                while right - 1 > left and a[right] == a[right - 1]:
                    count_right += 1
                    right -= 1
                total += count_left * count_right
                left += 1
                right -= 1
                
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of elements `n` and the target sum `K`. The subsequent values form the sorted array.
2. **Initialization**: Two pointers, `left` (starting at 0) and `right` (starting at `n-1`), are initialized to traverse the array from both ends towards the center.
3. **Traversal and Comparison**:
   - The loop runs while `left` is less than `right`.
   - The sum of elements at `left` and `right` is compared to `K`:
     - If the sum is too small, `left` is incremented to consider a larger element.
     - If the sum is too large, `right` is decremented to consider a smaller element.
     - If the sum equals `K`, we check if the elements are the same or distinct:
       - **Same Elements**: The entire segment from `left` to `right` consists of the same value. The number of valid pairs in this segment is calculated using the combination formula `count * (count - 1) / 2`, and the loop breaks as all pairs in this segment are counted.
       - **Distinct Elements**: The number of duplicates for both the left and right elements are counted. The total pairs for this combination is the product of these counts. Both pointers are then moved past their duplicate segments.
4. **Output**: The total count of valid pairs is printed.

This approach efficiently handles the problem by leveraging the sorted nature of the array and the two-pointer technique, ensuring optimal performance with a time complexity of O(n).