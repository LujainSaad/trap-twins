To solve this problem, we need to count the number of inversions in an array. An inversion is defined as a pair of indices (i, j) such that i < j and a[i] > a[j]. The solution involves efficiently counting these inversions, especially given the constraints where the array size can be as large as 200,000 elements.

### Approach
The approach leverages a modified merge sort algorithm to count inversions during the sorting process. The key insight is that during the merge step of merge sort, whenever an element from the right half of the array is placed before elements in the left half, all remaining elements in the left half form inversions with the current element from the right half. This allows us to count inversions in O(n log n) time, which is optimal for this problem.

1. **Divide and Conquer**: The array is recursively divided into halves until each sub-array contains a single element.
2. **Merge and Count**: During the merge step, we count inversions by comparing elements from the left and right halves. If an element from the right half is smaller than an element from the left half, all remaining elements in the left half are counted as inversions with the current right element.
3. **Combine Results**: The total inversion count is the sum of inversions counted in the left half, the right half, and during the merge step.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    if n <= 1:
        print(0)
        return

    temp = [0] * n
    total_inv = 0
    size = 1
    while size < n:
        for start in range(0, n, 2 * size):
            mid = min(start + size, n)
            end = min(start + 2 * size, n)
            i = start
            j = mid
            k = start
            while i < mid and j < end:
                if arr[i] <= arr[j]:
                    temp[k] = arr[i]
                    i += 1
                else:
                    temp[k] = arr[j]
                    j += 1
                    total_inv += mid - i
                k += 1
            while i < mid:
                temp[k] = arr[i]
                i += 1
                k += 1
            while j < end:
                temp[k] = arr[j]
                j += 1
                k += 1
            for idx in range(start, end):
                arr[idx] = temp[idx]
        size *= 2
    print(total_inv)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line is the number of elements `n`, and the second line contains the array elements.
2. **Base Case Handling**: If the array has 0 or 1 element, the inversion count is 0.
3. **Merge Sort with Inversion Counting**: 
   - **Initialization**: A temporary array `temp` is used for merging sorted sub-arrays, and `total_inv` keeps track of the inversion count.
   - **Iterative Merge Sort**: The array is processed in passes. For each pass, the array is divided into segments of size `size`, which doubles after each pass.
   - **Merging Segments**: For each segment, the left and right halves are merged. During merging, if an element from the right half is smaller than an element from the left half, the remaining elements in the left half contribute to the inversion count (`mid - i`).
   - **Copying Back**: After merging, the sorted segment is copied back to the original array.
4. **Output**: The total inversion count is printed after processing all segments.

This approach efficiently counts inversions by leveraging the properties of merge sort, ensuring optimal performance even for large input sizes. The time complexity is O(n log n), and the space complexity is O(n) due to the temporary array used during merging.