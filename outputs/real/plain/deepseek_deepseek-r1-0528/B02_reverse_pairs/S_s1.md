To solve this problem, we need to count the number of inversions in an array where an inversion is defined as a pair of indices (i, j) such that i < j and the element at i is strictly greater than the element at j. The solution involves efficiently counting these inversions using a modified merge sort algorithm, which allows us to achieve an O(n log n) time complexity.

### Approach
1. **Problem Analysis**: The problem requires counting all pairs (i, j) in an array where i < j and array[i] > array[j]. The straightforward approach of checking all pairs would result in O(n^2) time complexity, which is inefficient for large arrays (n up to 200,000). Hence, we need a more efficient method.
2. **Algorithm Selection**: The merge sort-based inversion counting algorithm is chosen because it efficiently counts inversions during the sorting process. The key insight is that during the merge step, whenever an element from the right subarray is placed before elements in the left subarray, all remaining elements in the left subarray form inversions with the current element from the right subarray.
3. **Complexity Analysis**: The merge sort algorithm runs in O(n log n) time, making it suitable for large input sizes. The space complexity is O(n) due to the temporary array used during merging.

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
    from_arr = arr
    to_arr = temp
    inv_count = 0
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
                if from_arr[i] <= from_arr[j]:
                    to_arr[k] = from_arr[i]
                    i += 1
                else:
                    to_arr[k] = from_arr[j]
                    j += 1
                    inv_count += mid - i
                k += 1
                
            while i < mid:
                to_arr[k] = from_arr[i]
                i += 1
                k += 1
                
            while j < end:
                to_arr[k] = from_arr[j]
                j += 1
                k += 1
                
            start = end
            
        from_arr, to_arr = to_arr, from_arr
        size *= 2
        
    print(inv_count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of elements `n`, followed by the array elements.
2. **Base Case Handling**: If the array has 0 or 1 element, the inversion count is 0.
3. **Initialization**: A temporary array `temp` is initialized to store intermediate results during merging. The `from_arr` points to the original array, and `to_arr` points to the temporary array.
4. **Merge Sort with Inversion Counting**: The algorithm processes the array in passes, doubling the segment size in each pass. For each segment:
   - **Splitting**: The current segment is split into left and right subarrays.
   - **Merging**: While merging, if an element from the right subarray is smaller than an element from the left subarray, it indicates inversions. The number of inversions is incremented by the number of remaining elements in the left subarray.
   - **Copying Remaining Elements**: Any remaining elements in the left or right subarrays are copied to the result array.
5. **Array Swapping**: After processing all segments of the current size, the roles of `from_arr` and `to_arr` are swapped to prepare for the next pass.
6. **Output**: The total inversion count is printed after processing all passes.

This approach efficiently counts inversions by leveraging the merge sort algorithm, ensuring optimal performance for large input sizes.