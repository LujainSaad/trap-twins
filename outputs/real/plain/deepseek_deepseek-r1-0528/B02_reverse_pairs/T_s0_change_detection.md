The problem is a variation of the classic **Inversion Count** problem. 

### Well-Known Problem: **Inversion Count**
- **Definition**: Count the number of pairs (i, j) in an array where \(i < j\) and \(a_i > a_j\).
- **Common Solution**: Efficiently solved using a **divide and conquer** approach (similar to merge sort) with \(O(n \log n)\) time complexity.

### Key Differences in This Problem
1. **Condition Variation**:
   - **Classic Inversion**: Counts pairs where \(a_i > a_j\).
   - **This Problem**: Counts pairs where \(a_i > 2 \cdot a_j\).

2. **Counting Logic**:
   - **Classic Inversion**: During the merge step, when an element from the right half is smaller than an element from the left half, all remaining elements in the left half are counted as inversions.
   - **This Problem**: Uses a separate pointer to count elements in the right half satisfying \(2 \cdot a_j < a_i\) for each \(a_i\) in the left half. This requires an additional pass over the right half for each left element.

3. **Handling Negative Numbers**:
   - **Classic Inversion**: Negative numbers don't introduce special cases since the condition \(a_i > a_j\) relies on relative magnitudes.
   - **This Problem**: The condition \(a_i > 2 \cdot a_j\) behaves differently with negatives (e.g., if \(a_j\) is negative, \(2 \cdot a_j\) is more negative, making \(a_i > 2 \cdot a_j\) easier to satisfy). The solution naturally handles this via the sorted order and pointer traversal.

### Why the Same Approach Works
The divide and conquer strategy (merge sort variant) remains effective because:
- The sorted subarrays allow efficient counting of valid cross pairs using a two-pointer technique.
- The stricter condition \(a_i > 2 \cdot a_j\) is checked during the cross-counting step without altering the core merge sort structure.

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
    
    def merge_sort_count(arr):
        if len(arr) <= 1:
            return arr, 0
        mid = len(arr) // 2
        left_arr, left_count = merge_sort_count(arr[:mid])
        right_arr, right_count = merge_sort_count(arr[mid:])
        cross_count = count_cross(left_arr, right_arr)
        merged_arr = merge(left_arr, right_arr)
        total_count = left_count + right_count + cross_count
        return merged_arr, total_count
        
    def count_cross(left, right):
        ptr = 0
        total = 0
        for x in left:
            while ptr < len(right) and 2 * right[ptr] < x:
                ptr += 1
            total += ptr
        return total
        
    def merge(left, right):
        i = 0
        j = 0
        merged = []
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged
        
    _, count = merge_sort_count(arr)
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read and parsed into an integer `n` and an array `arr`.
2. **Merge Sort with Counting**:
   - **Base Case**: Arrays of size 0 or 1 are trivially sorted with 0 valid pairs.
   - **Divide**: The array is split into left and right halves.
   - **Conquer**: Recursively count valid pairs within each half.
   - **Combine**: Count cross pairs between halves where \(a_i > 2 \cdot a_j\) using a pointer, then merge the sorted halves.
3. **Cross-Counting**:
   - For each element in the left half, traverse the right half to count elements satisfying \(2 \cdot \text{right}[ptr] < \text{left}[x]\).
   - The pointer `ptr` efficiently tracks the count without resetting due to the sorted order.
4. **Merging**: Standard merge of two sorted arrays.
5. **Output**: The total count of valid pairs is printed.

This approach efficiently handles the problem in \(O(n \log n)\) time, leveraging the divide and conquer strategy of inversion count with a modified condition.