To solve this problem, we need to count the number of pairs of indices (i, j) in an array such that i < j and the element at index i is greater than twice the element at index j (i.e., \(a_i > 2 \cdot a_j\)). Given the constraints where \(n\) can be as large as \(2 \cdot 10^5\), an efficient solution is required to handle the problem within feasible time complexity.

### Approach
1. **Divide and Conquer with Modified Merge Sort**: The solution leverages a divide and conquer strategy similar to the merge sort algorithm. The key insight is to count the valid pairs during the merging step of the sort.
2. **Recursive Splitting**: The array is recursively split into two halves until each sub-array contains a single element. The valid pairs within each half are counted during the recursive calls.
3. **Cross Pair Counting**: During the merge step, we count the valid pairs where one element is from the left half and the other from the right half. Since both halves are sorted, we can efficiently count these pairs using a two-pointer technique.
4. **Efficiency**: The algorithm ensures that each element is processed in \(O(\log n)\) time during the merge steps, leading to an overall time complexity of \(O(n \log n)\), which is optimal for the given constraints.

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
1. **Reading Input**: The input is read from standard input, where the first value is the number of elements \(n\) and the subsequent values form the array.
2. **Merge Sort with Counting**: The `merge_sort_count` function recursively splits the array into halves, sorts them, and counts valid pairs within each half.
3. **Cross Pair Counting**: The `count_cross` function counts pairs where an element from the left half is greater than twice an element from the right half. This is done efficiently using a pointer that traverses the right half once for the entire left half.
4. **Merging Sorted Halves**: The `merge` function combines two sorted halves into a single sorted array, which is necessary for the efficient counting during the merge steps.
5. **Output Result**: The total count of valid pairs is printed after processing the entire array.

This approach efficiently handles the problem by leveraging the properties of merge sort and ensures optimal performance with a time complexity of \(O(n \log n)\).