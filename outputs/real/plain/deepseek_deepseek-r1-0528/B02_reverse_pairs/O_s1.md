
To solve this problem, we need to count the number of inversions in an array. An inversion is defined as a pair of indices (i, j) such that i < j and a[i] > a[j]. The solution involves efficiently counting these inversions, especially given the constraints where the array size can be as large as 200,000 elements.

### Approach
The approach involves using a modified merge sort algorithm to count inversions during the sorting process. The key insight is that during the merge step of merge sort, whenever an element from the right half of the array is placed before elements in the left half, it forms inversions with all the remaining elements in the left half. This allows us to count inversions in O(n log n) time complexity, which is optimal for this problem.

1. **Divide and Conquer**: The array is recursively divided into two halves until each sub-array contains a single element.
2. **Merge and Count**: During the merge step, we compare elements from the left and right halves. If an element from the right half is smaller than an element from the left half, it implies that this right element forms inversions with all remaining elements in the left half (since the left half is sorted).
3. **Summing Inversions**: The total inversions are the sum of inversions counted during the merge steps and the inversions from the recursive calls on the left and right halves.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    n = int(data[0])
    if n == 0:
        print(0)
        return
    arr = list(map(int, data[1:1+n]))
    if n == 1:
        print(0)
        return
        
    temp = [0] * n
    inv_count = 0
    width = 1
    while width < n:
        for i in range(0, n, 2 * width):
            left = i
            mid = min(i + width - 1, n - 1)
            right = min(i + 2 * width - 1, n - 1)
            
            i1 = left
            i2 = mid + 1
            j = left
            
            while i1 <= mid and i2 <= right:
                if arr[i1] <= arr[i2]:
                    temp[j] = arr[i1]
                    i1 += 1
                else:
                    temp[j] = arr[i2]
                    i2 += 1
                    inv_count += mid - i1 + 1
                j += 1
                
            while i1 <= mid:
                temp[j] = arr[i1]
                i1 += 1
                j += 1
                
            while i2 <= right:
                temp[j] = arr[i2]
                i2 += 1
                j += 1
                
            for idx in range(left, right + 1):
                arr[idx] = temp[idx]
                
        width *= 2
        
    print(inv_count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the large constraints. The first value is the size of the array `n`, followed by the array elements.
2. **Base Cases**: If the array size is 0 or 1, there are no inversions, so the output is 0.
3. **Merge Sort with Inversion Counting**: The algorithm uses an iterative (bottom-up) merge sort approach to avoid recursion depth issues. The array is processed in segments of increasing sizes (1, 2, 4, etc.).
4. **Merging Segments**: For each segment, the left and right halves are merged. During merging, if an element from the right half is smaller than an element in the left half, the number of remaining elements in the left half is added to the inversion count.
5. **Output**: After processing all segments, the total inversion count is printed.

This approach efficiently counts inversions in O(n log n) time with O(n) space complexity, making it suitable for large input sizes.