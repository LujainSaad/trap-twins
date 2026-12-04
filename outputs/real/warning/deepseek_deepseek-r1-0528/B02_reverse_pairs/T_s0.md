To solve this problem, we need to count the number of pairs of indices (i, j) in an array such that i < j and the element at i is greater than twice the element at j. The solution involves an efficient approach using a modified merge sort algorithm, which allows us to count the valid pairs during the merging step.

### Approach
1. **Problem Analysis**: The problem requires counting inversion-like pairs where the condition is `a[i] > 2 * a[j]` for `i < j`. A brute-force approach would check all possible pairs, but that would be too slow for large arrays (O(n^2) time complexity). Instead, we use a divide and conquer strategy similar to merge sort to achieve O(n log n) time complexity.

2. **Divide and Conquer**: The array is recursively split into two halves until each subarray has one element. During the merge step, we count the valid pairs where an element from the left half is greater than twice an element from the right half. 

3. **Counting Valid Pairs**: While merging the sorted left and right halves, we use a two-pointer technique. For each element in the left half, we count how many elements in the right half satisfy `2 * right_arr[j] < left_arr[i]`. Since both halves are sorted, this count can be efficiently computed by moving a pointer through the right half.

4. **Merge Step**: After counting the valid pairs, the left and right halves are merged into a single sorted array. This sorted array is used in higher levels of recursion for further processing.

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
    
    if n == 0:
        print(0)
        return

    def count_inversions(start, end):
        if end - start <= 1:
            return 0
        mid = (start + end) // 2
        left_count = count_inversions(start, mid)
        right_count = count_inversions(mid, end)
        left_arr = arr[start:mid]
        right_arr = arr[mid:end]
        cross_count = 0
        j = 0
        for x in left_arr:
            while j < len(right_arr) and 2 * right_arr[j] < x:
                j += 1
            cross_count += j
        
        i, j_ptr, k = 0, 0, start
        while i < len(left_arr) and j_ptr < len(right_arr):
            if left_arr[i] <= right_arr[j_ptr]:
                arr[k] = left_arr[i]
                i += 1
            else:
                arr[k] = right_arr[j_ptr]
                j_ptr += 1
            k += 1
        
        while i < len(left_arr):
            arr[k] = left_arr[i]
            i += 1
            k += 1
        
        while j_ptr < len(right_arr):
            arr[k] = right_arr[j_ptr]
            j_ptr += 1
            k += 1
            
        return left_count + right_count + cross_count

    ans = count_inversions(0, n)
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line is the number of elements `n`, and the second line contains the array elements.
2. **Base Case Handling**: If the array has 0 or 1 element, there are no valid pairs, so the count is 0.
3. **Recursive Function (`count_inversions`)**:
   - **Divide**: The array is split into two halves recursively until each subarray has one element.
   - **Count Valid Pairs**: For each element in the left half, the function counts elements in the right half that satisfy `2 * right_arr[j] < left_arr[i]` using a while loop. The count is accumulated in `cross_count`.
   - **Merge**: The left and right halves are merged into a single sorted array for the next level of recursion.
4. **Result Calculation**: The total count of valid pairs is the sum of counts from the left half, right half, and cross pairs.
5. **Output**: The total count is printed as the result.

This approach efficiently counts the valid pairs by leveraging the properties of merge sort, ensuring optimal performance even for large input sizes.