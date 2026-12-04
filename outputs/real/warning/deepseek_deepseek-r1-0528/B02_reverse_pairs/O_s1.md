To solve this problem, we need to count the number of inversions in an array. An inversion is defined as a pair of indices (i, j) such that i < j and a[i] > a[j]. Given the constraints where the array size can be as large as 200,000, an efficient algorithm is required. The optimal approach involves using a modified merge sort algorithm that counts inversions during the merging step.

### Approach
1. **Problem Analysis**: The problem requires counting all pairs (i, j) where i < j and a[i] > a[j]. A brute-force approach would check all possible pairs, resulting in O(n^2) time complexity, which is infeasible for large n (up to 200,000). Instead, we use a divide-and-conquer strategy inspired by merge sort to achieve O(n log n) time complexity.
2. **Merge Sort Modification**: The merge sort algorithm is modified to count inversions during the merge step. When merging two sorted sub-arrays, if an element from the right sub-array is placed before an element in the left sub-array, it forms inversions with all remaining elements in the left sub-array.
3. **Efficiency**: The merge sort approach efficiently counts inversions by leveraging the sorted nature of sub-arrays during the merge step. Each inversion is counted exactly once when the elements from the two sub-arrays are compared.
4. **Implementation**: The iterative bottom-up merge sort is used to avoid recursion depth issues and optimize memory usage. The algorithm processes the array in passes, merging adjacent sub-arrays of increasing sizes (1, 2, 4, etc.), and counts inversions during each merge operation.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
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
        start = 0
        while start < n:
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
            start = start + 2 * size
        arr, temp = temp, arr
        size *= 2
        
    print(total_inv)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of elements `n`, followed by the array elements.
2. **Base Case Handling**: If the array has 0 or 1 element, there are no inversions, so the output is 0.
3. **Initialization**: An auxiliary array `temp` of size `n` is initialized to store intermediate results during merging. The variable `total_inv` accumulates the inversion count.
4. **Merge Passes**: The algorithm processes the array in passes with increasing sub-array sizes (1, 2, 4, etc.). For each pass, adjacent sub-arrays are merged:
   - **Merging with Inversion Count**: During merging, if an element from the right sub-array is smaller than an element in the left sub-array, it indicates inversions with all remaining elements in the left sub-array. The count of these inversions is added to `total_inv`.
   - **Copying Remaining Elements**: After comparing elements, any remaining elements in the left or right sub-arrays are copied to the temporary array.
5. **Array Swapping**: After each pass, the roles of the original array and the temporary array are swapped to prepare for the next pass.
6. **Output**: After all passes, the total inversion count is printed.

This approach efficiently counts inversions in O(n log n) time with O(n) space complexity, making it suitable for large input sizes.