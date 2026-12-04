
To solve this problem, we need to count the number of pairs of indices (i, j) in a sorted array such that i < j and the sum of the elements at these indices equals a given target K. The array is provided in non-decreasing order, which allows us to use an efficient two-pointer approach to solve the problem in linear time.

### Approach
1. **Two-Pointer Technique**: We initialize two pointers, `left` starting at the beginning of the array and `right` starting at the end. 
2. **Sum Comparison**: For each pair of elements pointed to by `left` and `right`, we compute their sum:
   - If the sum equals K, we count all valid pairs in the current duplicate segments. Specifically:
     - We count the number of consecutive duplicates starting from `left` (count_left).
     - We count the number of consecutive duplicates starting from `right` (count_right).
     - If the elements at `left` and `right` are the same, the entire segment between them consists of the same element. The number of pairs in this segment is given by the combination formula `n*(n-1)/2`, where `n` is the length of the segment.
     - If the elements are different, the total pairs are `count_left * count_right`.
     - We then move both pointers past their respective duplicate segments.
   - If the sum is less than K, we move the `left` pointer past all duplicates of the current element to increase the sum.
   - If the sum is greater than K, we move the `right` pointer past all duplicates of the current element to decrease the sum.
3. **Termination**: The loop continues until the `left` pointer is no longer less than the `right` pointer.

This approach efficiently handles duplicates and ensures that each element is processed in constant time on average, leading to an overall time complexity of O(n).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    left = 0
    right = n - 1
    ans = 0
    
    while left < right:
        s = arr[left] + arr[right]
        if s == K:
            i = left
            while i <= right and arr[i] == arr[left]:
                i += 1
            count_left = i - left
            
            j = right
            while j >= left and arr[j] == arr[right]:
                j -= 1
            count_right = right - j
            
            if arr[left] == arr[right]:
                seg_len = right - left + 1
                ans += seg_len * (seg_len - 1) // 2
            else:
                ans += count_left * count_right
                
            left = i
            right = j
            
        elif s < K:
            current = arr[left]
            while left <= right and arr[left] == current:
                left += 1
        else:
            current = arr[right]
            while right >= left and arr[right] == current:
                right -= 1
                
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which includes the number of elements `n`, the target sum `K`, and the sorted array of integers.
2. **Initialization**: Two pointers, `left` (starting at 0) and `right` (starting at `n-1`), are initialized to traverse the array from both ends towards the center.
3. **Loop Until Pointers Meet**: The loop continues as long as `left` is less than `right`:
   - **Sum Calculation**: The sum of elements at `left` and `right` is computed.
   - **Sum Equals K**: 
     - Count consecutive duplicates from the `left` and `right` pointers.
     - If the elements at `left` and `right` are the same, the number of valid pairs in the segment is calculated using the combination formula.
     - If the elements are different, the total pairs are the product of the counts of duplicates from both ends.
     - Both pointers are moved past their duplicate segments.
   - **Sum Less Than K**: The `left` pointer is incremented past all duplicates of the current element to potentially increase the sum.
   - **Sum Greater Than K**: The `right` pointer is decremented past all duplicates of the current element to potentially decrease the sum.
4. **Output Result**: The total count of valid pairs is printed.

This approach efficiently handles the problem by leveraging the sorted nature of the array and skipping duplicates, ensuring optimal performance even for large input sizes.