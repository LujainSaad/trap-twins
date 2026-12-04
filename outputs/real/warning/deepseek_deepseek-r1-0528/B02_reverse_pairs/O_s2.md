To solve this problem, we need to count the number of inversions in an array. An inversion is defined as a pair of indices (i, j) such that i < j and a[i] > a[j]. The solution involves efficiently counting these inversions, especially given the constraints where the array size can be as large as 200,000 elements.

### Approach
The optimal approach to solve this problem is to use a modified version of the Merge Sort algorithm, which efficiently counts inversions during the merging process. The key idea is that during the merge step of Merge Sort, whenever an element from the right subarray is placed into the merged array before an element from the left subarray, it indicates the presence of inversions. Specifically, all remaining elements in the left subarray at that point are greater than the current element in the right subarray, contributing to the inversion count.

1. **Divide and Conquer**: The array is recursively divided into two halves until each subarray contains a single element.
2. **Merge and Count**: While merging the sorted subarrays, we count inversions. For every element taken from the right subarray before all elements in the left subarray, the number of remaining elements in the left subarray is added to the inversion count.
3. **Iterative Merge Sort**: To avoid recursion depth issues and optimize space, an iterative (bottom-up) Merge Sort is used. This approach processes the array in passes, doubling the segment size in each pass until the entire array is sorted.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    temp = [0] * n
    A = arr
    total_inv = 0
    width = 1
    while width < n:
        for i in range(0, n, 2 * width):
            left = i
            mid = min(i + width, n)
            right = min(i + 2 * width, n)
            i1 = left
            i2 = mid
            j = left
            while i1 < mid and i2 < right:
                if A[i1] <= A[i2]:
                    temp[j] = A[i1]
                    i1 += 1
                else:
                    temp[j] = A[i2]
                    i2 += 1
                    total_inv += mid - i1
                j += 1
            while i1 < mid:
                temp[j] = A[i1]
                i1 += 1
                j += 1
            while i2 < right:
                temp[j] = A[i2]
                i2 += 1
                j += 1
        A, temp = temp, A
        width *= 2
        
    print(total_inv)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Initialization**: A temporary array `temp` is initialized to store intermediate results during merging. The array `A` initially points to the input array.
3. **Iterative Merge Sort**: The outer loop processes the array in segments of increasing sizes (1, 2, 4, etc.). For each segment size, the inner loop processes pairs of segments:
   - **Merging Segments**: For each segment pair, elements from the left and right segments are compared. If an element from the right segment is smaller, it is placed in the temporary array, and the remaining elements in the left segment contribute to the inversion count.
   - **Handling Remaining Elements**: Any remaining elements in either segment are copied to the temporary array.
4. **Swapping Arrays**: After processing all segments of the current size, the roles of the original and temporary arrays are swapped to prepare for the next pass.
5. **Output**: The total inversion count is printed after processing all segment sizes.

This approach efficiently counts inversions in O(n log n) time, which is optimal for the given problem constraints. The iterative method ensures that we avoid recursion depth issues and efficiently manage memory usage.