To solve this problem, we need to count the number of inversions in an array where an inversion is defined as a pair of indices (i, j) such that i < j and arr[i] > arr[j]. The solution efficiently counts these inversions using a modified merge sort algorithm, which has a time complexity of O(n log n), making it suitable for large input sizes up to 200,000 elements.

### Approach
1. **Problem Analysis**: The problem requires counting the number of inversions in an array. An inversion occurs when a pair of elements (i, j) satisfies i < j and arr[i] > arr[j]. The straightforward approach of checking all pairs would result in O(n^2) time complexity, which is infeasible for large n (up to 200,000).

2. **Algorithm Selection**: The optimal approach uses a divide-and-conquer strategy similar to merge sort. The array is recursively divided into halves, and inversions are counted in three parts:
   - Inversions within the left half.
   - Inversions within the right half.
   - Inversions between the left and right halves during the merge step.

3. **Merge Step Modification**: During the merge step, whenever an element from the right half is placed before an element in the left half, it indicates that all remaining elements in the left half are greater than the current right element. Thus, the number of inversions increases by the count of remaining elements in the left half.

4. **Iterative Merge Sort**: To avoid recursion depth issues and optimize space, an iterative bottom-up merge sort is used. This approach processes the array in passes, doubling the segment size in each pass, and merges adjacent segments while counting inversions.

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
        
    temp_arr = [0] * n
    total_inv = 0
    width = 1
    source = arr
    dest = temp_arr
    
    while width < n:
        i = 0
        while i < n:
            left = i
            mid = min(i + width, n)
            right = min(i + 2 * width, n)
            p1 = left
            p2 = mid
            p = left
            
            while p1 < mid and p2 < right:
                if source[p1] <= source[p2]:
                    dest[p] = source[p1]
                    p1 += 1
                else:
                    dest[p] = source[p2]
                    p2 += 1
                    total_inv += mid - p1
                p += 1
                
            while p1 < mid:
                dest[p] = source[p1]
                p1 += 1
                p += 1
                
            while p2 < right:
                dest[p] = source[p2]
                p2 += 1
                p += 1
                
            i = i + 2 * width
            
        source, dest = dest, source
        width *= 2
        
    print(total_inv)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of elements `n`, followed by `n` integers representing the array.
2. **Base Case Handling**: If the array has 0 or 1 element, the inversion count is 0.
3. **Initialization**: A temporary array `temp_arr` is initialized to store intermediate merge results. Variables `source` and `dest` are used to reference the current and destination arrays during merging.
4. **Iterative Merge Sort**: The algorithm processes the array in passes. In each pass, segments of size `width` are merged:
   - **Segments Division**: For each segment starting at index `i`, the left half is `[i, i+width)`, and the right half is `[i+width, i+2*width)`, adjusted to avoid out-of-bounds access.
   - **Merging and Counting Inversions**: During merging, if an element from the right half is smaller than an element in the left half, all remaining elements in the left half contribute to the inversion count.
5. **Swapping Arrays**: After processing all segments in a pass, the source and destination arrays are swapped to prepare for the next pass.
6. **Output**: The total inversion count is printed after all passes.

This approach efficiently counts inversions by leveraging the merge sort algorithm's divide-and-conquer strategy, ensuring optimal performance for large inputs.