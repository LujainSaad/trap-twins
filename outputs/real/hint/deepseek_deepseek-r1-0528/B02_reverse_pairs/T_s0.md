To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the element at index i is greater than twice the element at index j (i.e., \(a_i > 2 \cdot a_j\)). Given the constraints where \(n\) can be as large as \(2 \cdot 10^5\), a brute-force approach checking all pairs would be too slow. Instead, we use a divide-and-conquer strategy similar to merge sort to efficiently count the valid pairs.

### Approach
1. **Divide and Conquer**: The problem is split into smaller subproblems by recursively dividing the array into two halves until each sub-array contains one element or is empty.
2. **Count Valid Pairs**: For each merge step, we count the valid pairs where one element is from the left half and the other from the right half. Specifically, for each element in the left half, we count how many elements in the right half satisfy \(2 \cdot \text{right element} < \text{left element}\).
3. **Merge Sorted Arrays**: After counting the valid pairs, the left and right halves are merged into a single sorted array to facilitate further processing in higher recursion levels.
4. **Combine Results**: The total count of valid pairs is the sum of counts from the left half, the right half, and the cross pairs counted during the merge step.

This approach efficiently counts the valid pairs in \(O(n \log n)\) time complexity by leveraging the sorted nature of the sub-arrays during the merge step, allowing us to use a two-pointer technique for counting.

### Solution Code
```python
import sys

def merge_sort_count(arr):
    if len(arr) <= 1:
        return 0, arr
    mid = len(arr) // 2
    left_arr = arr[:mid]
    right_arr = arr[mid:]
    left_count, sorted_left = merge_sort_count(left_arr)
    right_count, sorted_right = merge_sort_count(right_arr)
    cross_count = 0
    j = 0
    for x in sorted_left:
        while j < len(sorted_right) and 2 * sorted_right[j] < x:
            j += 1
        cross_count += j
    
    merged = []
    i_ptr, j_ptr = 0, 0
    while i_ptr < len(sorted_left) and j_ptr < len(sorted_right):
        if sorted_left[i_ptr] <= sorted_right[j_ptr]:
            merged.append(sorted_left[i_ptr])
            i_ptr += 1
        else:
            merged.append(sorted_right[j_ptr])
            j_ptr += 1
    merged.extend(sorted_left[i_ptr:])
    merged.extend(sorted_right[j_ptr:])
    
    total_count = left_count + right_count + cross_count
    return total_count, merged

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    count, _ = merge_sort_count(arr)
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line is the number of elements \(n\), and the second line contains the array elements.
2. **Recursive Sorting and Counting**: The `merge_sort_count` function recursively splits the array into left and right halves. For each recursive call, it returns the count of valid pairs and the sorted sub-array.
3. **Counting Cross Pairs**: During the merge step, for each element in the left half, the function counts elements in the right half that satisfy \(2 \cdot \text{right element} < \text{left element}\) using a while loop that efficiently traverses the right half.
4. **Merging Sorted Halves**: The left and right halves are merged into a single sorted array to maintain the sorted order for higher recursion levels.
5. **Output Result**: The total count of valid pairs from the left, right, and cross pairs is printed as the result.

This approach efficiently counts the valid pairs by leveraging the properties of merge sort, ensuring optimal performance even for large input sizes.