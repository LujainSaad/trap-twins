To solve this problem, we need to count the number of inversions in an array. An inversion is defined as a pair of indices (i, j) such that i < j and a[i] > a[j]. Given the constraints where the array size can be as large as 200,000, an efficient algorithm is required. The solution leverages a modified merge sort algorithm to count inversions in O(n log n) time complexity.

### Approach
1. **Problem Analysis**: The task is to count inversions in an array. The straightforward approach of checking all pairs (i, j) would result in O(n^2) time complexity, which is infeasible for large n (up to 200,000).
2. **Intuition**: The merge sort algorithm can be adapted to count inversions efficiently. During the merge step, whenever an element from the right segment is placed before elements in the left segment, it indicates that these elements form inversions with all remaining elements in the left segment.
3. **Algorithm Selection**: The iterative bottom-up merge sort approach is chosen for its efficiency and to avoid recursion depth issues. This approach processes the array in passes, merging adjacent segments of increasing sizes (1, 2, 4, etc.), and counts inversions during each merge step.
4. **Complexity Analysis**: The algorithm runs in O(n log n) time due to the logarithmic number of passes, each processing all elements. The space complexity is O(n) for the temporary array used during merging.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    temp = [0] * n
    inv_count = 0
    width = 1
    while width < n:
        i = 0
        while i < n:
            mid = min(i + width, n)
            right_end = min(i + 2 * width, n)
            i1 = i
            i2 = mid
            j = i
            
            while i1 < mid and i2 < right_end:
                if arr[i1] <= arr[i2]:
                    temp[j] = arr[i1]
                    i1 += 1
                else:
                    temp[j] = arr[i2]
                    i2 += 1
                    inv_count += mid - i1
                j += 1
            
            while i1 < mid:
                temp[j] = arr[i1]
                i1 += 1
                j += 1
                
            while i2 < right_end:
                temp[j] = arr[i2]
                i2 += 1
                j += 1
                
            for k in range(i, right_end):
                arr[k] = temp[k]
                
            i += 2 * width
        width *= 2
        
    print(inv_count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the array size `n`, followed by the array elements.
2. **Initialization**: A temporary array `temp` of size `n` is initialized to store merged segments during the sorting process. The variable `inv_count` keeps track of the inversion count.
3. **Iterative Merge Sort**: The algorithm processes the array in passes. Each pass merges adjacent segments of size `width` (starting from 1 and doubling each pass).
4. **Merging Segments**: For each segment pair:
   - **Left Segment**: From index `i` to `mid-1`.
   - **Right Segment**: From index `mid` to `right_end-1`.
   - During merging, if an element from the right segment is smaller than an element from the left segment, it indicates inversions with all remaining elements in the left segment. The count of such inversions is added to `inv_count`.
5. **Copying Back**: After merging segments into the temporary array, the sorted segment is copied back to the original array.
6. **Output**: After processing all passes, the total inversion count `inv_count` is printed.

This approach efficiently counts inversions by leveraging the merge sort algorithm's merging step, ensuring optimal performance for large input sizes.