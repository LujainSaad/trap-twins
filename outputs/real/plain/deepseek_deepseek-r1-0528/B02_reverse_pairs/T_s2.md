To solve this problem, we need to count the number of pairs of indices (i, j) in an array such that i < j and the element at index i is greater than twice the element at index j (i.e., \(a_i > 2 \cdot a_j\)). The solution must efficiently handle large input sizes (up to \(2 \cdot 10^5\) elements) within feasible time complexity.

### Approach
1. **Problem Analysis**: The problem requires counting inversion-like pairs where the condition \(a_i > 2 \cdot a_j\) holds for \(i < j\). A brute-force approach checking all pairs would be \(O(n^2)\), which is infeasible for large \(n\). Instead, we use a divide-and-conquer strategy similar to merge sort, which efficiently counts such pairs in \(O(n \log n)\) time.

2. **Divide and Conquer with Merge Sort**:
   - **Splitting**: The array is recursively split into halves until each sub-array contains a single element.
   - **Counting Pairs**: For each merge step, we count pairs where one element is in the left half and the other in the right half, satisfying \(a_i > 2 \cdot a_j\). This is done using a two-pointer technique:
     - Traverse the left half and for each element, count elements in the right half where \(2 \cdot \text{right}[j] < \text{left}[i]\). Since both halves are sorted, this can be done in linear time.
   - **Merging**: The left and right halves are merged into a sorted array for the next level of processing.

3. **Iterative Merge Sort**: To avoid recursion depth issues and optimize performance, an iterative (bottom-up) merge sort is implemented. This approach processes the array in passes, doubling the block size each time, and counts cross pairs between adjacent blocks during each pass.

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
    total_count = 0
    width = 1
    data_arr = arr

    while width < len(data_arr):
        next_arr = []
        i = 0
        n_val = len(data_arr)
        while i < n_val:
            left = data_arr[i:i+width]
            right = data_arr[i+width: min(i+2*width, n_val)]
            
            j = 0
            cross = 0
            for x in left:
                while j < len(right) and 2 * right[j] < x:
                    j += 1
                cross += j
            total_count += cross

            i1, i2 = 0, 0
            merged = []
            while i1 < len(left) and i2 < len(right):
                if left[i1] <= right[i2]:
                    merged.append(left[i1])
                    i1 += 1
                else:
                    merged.append(right[i2])
                    i2 += 1
            if i1 < len(left):
                merged.extend(left[i1:])
            if i2 < len(right):
                merged.extend(right[i2:])
                
            next_arr.extend(merged)
            i += 2 * width
        
        data_arr = next_arr
        width *= 2

    print(total_count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of elements \(n\) and the subsequent values form the array.
2. **Initialization**: `total_count` is initialized to zero to accumulate the count of valid pairs. `data_arr` holds the current state of the array during processing.
3. **Iterative Merge Sort**:
   - **Block Processing**: The array is processed in blocks of increasing size (starting with 1). For each block size `width`, adjacent blocks are processed.
   - **Cross Pair Counting**: For each element in the left block, elements in the right block satisfying \(2 \cdot \text{right}[j] < \text{left}[i]\) are counted using a moving pointer `j` (since the right block is sorted).
   - **Merging Blocks**: The left and right blocks are merged into a single sorted block for the next pass.
4. **Output**: After processing all block sizes, `total_count` holds the number of valid pairs and is printed.

This approach efficiently counts the required pairs in \(O(n \log n)\) time by leveraging the properties of merge sort and a linear-time cross pair counting step during each merge phase. The iterative method ensures optimal performance and avoids recursion depth issues.