To solve this problem, we need to count the number of pairs of indices (i, j) in an array such that i < j and the element at index i is greater than twice the element at index j (i.e., \(a_i > 2 \cdot a_j\)). Given the constraints, a brute-force approach would be infeasible for large inputs, so we use a divide and conquer strategy similar to merge sort to efficiently count these pairs.

### Approach
1. **Divide and Conquer with Merge Sort**: The solution leverages the merge sort algorithm to recursively split the array into smaller subarrays, count the valid pairs within each subarray, and then count the valid pairs across the subarrays during the merge step.
2. **Cross Pair Counting**: During the merge step, we count pairs where one element is from the left subarray and the other from the right subarray. Since both subarrays are sorted, we can efficiently count these pairs using a single pass through the right subarray for each element in the left subarray.
3. **Efficiency**: The algorithm runs in \(O(n \log n)\) time due to the merge sort process, with the cross pair counting step being linear in the size of the subarrays.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    def merge_sort_count(a):
        if len(a) <= 1:
            return a, 0
        mid = len(a) // 2
        left_arr, left_count = merge_sort_count(a[:mid])
        right_arr, right_count = merge_sort_count(a[mid:])
        total_count = left_count + right_count
        
        j = 0
        for i in range(len(left_arr)):
            while j < len(right_arr) and right_arr[j] * 2 < left_arr[i]:
                j += 1
            total_count += j
        
        merged = []
        i_ptr = 0
        j_ptr = 0
        while i_ptr < len(left_arr) and j_ptr < len(right_arr):
            if left_arr[i_ptr] <= right_arr[j_ptr]:
                merged.append(left_arr[i_ptr])
                i_ptr += 1
            else:
                merged.append(right_arr[j_ptr])
                j_ptr += 1
        if i_ptr < len(left_arr):
            merged.extend(left_arr[i_ptr:])
        if j_ptr < len(right_arr):
            merged.extend(right_arr[j_ptr:])
            
        return merged, total_count
        
    _, count = merge_sort_count(arr)
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line is the number of elements \(n\) and the second line contains the array elements.
2. **Merge Sort with Counting**: The `merge_sort_count` function recursively splits the array into halves until the base case (single element) is reached. It then merges the sorted halves while counting valid pairs.
3. **Cross Pair Counting**: For each element in the left subarray, the function counts elements in the right subarray that satisfy \(2 \cdot \text{right\_arr}[j] < \text{left\_arr}[i]\). This is done efficiently by leveraging the sorted order of the subarrays, using a single pointer for the right subarray.
4. **Merging Subarrays**: The function merges the sorted left and right subarrays into a single sorted array, which is used for further merging steps.
5. **Output Result**: The total count of valid pairs is printed after processing the entire array.

This approach efficiently counts the required pairs by combining the divide and conquer strategy of merge sort with linear-time cross pair counting during the merge step, ensuring optimal performance for large inputs.