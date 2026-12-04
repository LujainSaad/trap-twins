
The problem is a variation of the classic inversion count problem, where we count pairs (i, j) such that i < j and a_i > a_j. Here, the condition is stricter: a_i > 2·a_j. 

### Approach
1. **Problem Analysis**: The task is to count pairs (i, j) in an array where i < j and the element at i is greater than twice the element at j. A brute-force approach would be O(n²), which is infeasible for large n (up to 2·10⁵). Instead, we use a divide-and-conquer strategy similar to merge sort, which efficiently counts such pairs in O(n log n) time.

2. **Divide and Conquer with Merge Sort**:
   - **Splitting**: The array is iteratively split into blocks of increasing size (starting with size 1) until the entire array is merged.
   - **Counting Pairs**: For each merge step, count pairs where one element is in the left block and the other in the right block, satisfying a_i > 2·a_j. This is done using a two-pointer technique:
     - Traverse the left block and for each element, count elements in the right block where 2·right[j] < left[i]. Since both blocks are sorted, this is linear time.
   - **Merging**: The left and right blocks are merged into a sorted block for the next pass.

3. **Complexity**: The algorithm processes the array in O(log n) passes (each pass is O(n)), resulting in an overall O(n log n) time complexity, which is optimal for the constraints.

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
    data_arr = arr
    width = 1
    n_val = n

    while width < n_val:
        next_arr = []
        i = 0
        while i < n_val:
            left = data_arr[i:i+width]
            right_start = i + width
            right_end = min(i + 2 * width, n_val)
            right = data_arr[right_start:right_end]
            
            j = 0
            cross = 0
            for x in left:
                while j < len(right) and x > 2 * right[j]:
                    j += 1
                cross += j
            total_count += cross

            merged = []
            i1, i2 = 0, 0
            len_left = len(left)
            len_right = len(right)
            while i1 < len_left and i2 < len_right:
                if left[i1] <= right[i2]:
                    merged.append(left[i1])
                    i1 += 1
                else:
                    merged.append(right[i2])
                    i2 += 1
            if i1 < len_left:
                merged.extend(left[i1:])
            if i2 < len_right:
                merged.extend(right[i2:])
                
            next_arr.extend(merged)
            i += 2 * width
        
        data_arr = next_arr
        n_val = len(data_arr)
        width *= 2

    print(total_count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of elements `n`, followed by the array elements.
2. **Initialization**: `total_count` is initialized to accumulate valid pairs. `data_arr` holds the current state of the array during processing.
3. **Iterative Merge Sort**:
   - **Block Processing**: The array is processed in blocks of increasing size (1, 2, 4, etc.). For each block size, adjacent blocks are processed.
   - **Cross Pair Counting**: For each element in the left block, elements in the right block satisfying `2·right[j] < left[i]` are counted using a moving pointer `j`.
   - **Merging Blocks**: The left and right blocks are merged into a single sorted block for the next pass.
4. **Output**: After processing all block sizes, `total_count` holds the number of valid pairs and is printed.

This approach efficiently counts the required pairs by leveraging merge sort's properties and a linear-time counting step during each merge phase, ensuring optimal performance for large inputs.