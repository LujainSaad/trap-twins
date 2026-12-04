To solve this problem, we need to count the number of inversions in an array where an inversion is defined as a pair of indices (i, j) such that i < j and arr[i] > arr[j]. The solution involves efficiently counting these inversions using a modified merge sort algorithm, which allows us to count inversions during the merging process.

### Approach
1. **Problem Analysis**: The problem requires counting the number of inversions in an array. An inversion occurs when a student on the left is strictly taller than a student on the right, regardless of their positions in the row. The challenge is to compute this efficiently for large arrays (up to 200,000 elements).

2. **Intuition**: The merge sort algorithm naturally lends itself to counting inversions. During the merge step of merge sort, whenever an element from the right half of the array is placed before an element in the left half, it indicates the presence of inversions. Specifically, all remaining elements in the left half are inversions with the current element from the right half.

3. **Algorithm Selection**: We use an iterative bottom-up merge sort approach to avoid recursion depth issues and optimize memory usage. The algorithm processes the array in passes, doubling the segment size in each pass. During each pass, segments are merged, and inversions are counted when elements from the right segment are placed before elements in the left segment.

4. **Complexity Analysis**: The algorithm runs in O(n log n) time due to the logarithmic number of passes (each pass processes the entire array in linear time). The space complexity is O(n) for the temporary array used during merging.

### Solution Code
```python
def count_inversions_iter(arr):
    n = len(arr)
    if n <= 1:
        return 0
    source = arr
    temp = [0] * n
    total_inv = 0
    size = 1
    while size < n:
        for start in range(0, n, 2 * size):
            mid = min(start + size, n)
            end = min(start + 2 * size, n)
            i = start
            j = mid
            k = start
            while i < mid and j < end:
                if source[i] <= source[j]:
                    temp[k] = source[i]
                    i += 1
                else:
                    temp[k] = source[j]
                    j += 1
                    total_inv += mid - i
                k += 1
            while i < mid:
                temp[k] = source[i]
                i += 1
                k += 1
            while j < end:
                temp[k] = source[j]
                j += 1
                k += 1
        source, temp = temp, source
        size *= 2
    return total_inv

def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:1 + n]))
    ans = count_inversions_iter(arr)
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The function `count_inversions_iter` initializes the source array as the input array and a temporary array of zeros. The inversion count starts at zero.
2. **Merge Passes**: The algorithm processes the array in passes. In each pass, the array is divided into segments of increasing sizes (starting with size 1). For each segment, the algorithm merges adjacent sub-segments.
3. **Merging and Counting Inversions**: During merging, elements from the left and right segments are compared. If an element from the right segment is smaller than an element from the left segment, it is placed next in the temporary array, and the remaining elements in the left segment contribute to the inversion count (since they are all larger than the current right segment element).
4. **Swapping Arrays**: After each pass, the source and temporary arrays are swapped to prepare for the next pass. The segment size is doubled for the next pass.
5. **Termination**: The process continues until the segment size exceeds the array length. The total inversion count is returned.
6. **Main Function**: The `main` function reads input, processes it using `count_inversions_iter`, and prints the result.

This approach efficiently counts inversions by leveraging the merge sort algorithm's merging step, ensuring optimal performance for large input sizes.