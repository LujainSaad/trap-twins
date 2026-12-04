To solve this problem, we need to count the number of inversions in an array. An inversion is defined as a pair of indices (i, j) such that i < j and a[i] > a[j]. The challenge is to compute this efficiently for large arrays (up to 200,000 elements), which requires an optimal solution with O(n log n) time complexity.

### Approach
The optimal approach involves using a modified merge sort algorithm to count inversions during the merging process. Here's a step-by-step breakdown:

1. **Divide and Conquer**: The array is recursively divided into smaller sub-arrays until each sub-array contains a single element.
2. **Merge and Count**: During the merging phase, whenever an element from the right sub-array is placed before elements in the left sub-array, it indicates the presence of inversions. Specifically, for each element in the right sub-array, the number of remaining elements in the left sub-array at that step gives the count of inversions involving that element.
3. **Iterative Merge Sort**: To avoid recursion depth issues and optimize space, an iterative (bottom-up) merge sort is used. This approach processes the array in passes, doubling the segment size in each pass until the entire array is sorted.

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
    
    if n <= 1:
        print(0)
        return
        
    aux = [0] * n
    inv_count = 0
    width = 1
    while width < n:
        for i in range(0, n, 2 * width):
            left = i
            mid = min(i + width, n)
            right = min(i + 2 * width, n)
            p1 = left
            p2 = mid
            p = left
            
            while p1 < mid and p2 < right:
                if arr[p1] <= arr[p2]:
                    aux[p] = arr[p1]
                    p1 += 1
                    p += 1
                else:
                    aux[p] = arr[p2]
                    p2 += 1
                    p += 1
                    inv_count += mid - p1
                    
            while p1 < mid:
                aux[p] = arr[p1]
                p1 += 1
                p += 1
                
            while p2 < right:
                aux[p] = arr[p2]
                p2 += 1
                p += 1
                
        arr, aux = aux, arr
        width *= 2
        
    print(inv_count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Base Case Handling**: If the array has 0 or 1 element, there are no inversions, so the output is 0.
3. **Initialization**: An auxiliary array `aux` is initialized to store intermediate results during merging. The variable `inv_count` keeps track of the inversion count.
4. **Iterative Merge Sort**:
   - **Width Doubling**: The algorithm processes the array in segments of increasing sizes (1, 2, 4, etc.).
   - **Merging Segments**: For each segment, the left and right halves are merged. During merging, if an element from the right half is smaller than an element in the left half, the remaining elements in the left half contribute to the inversion count.
   - **Swapping Arrays**: After processing all segments of a given size, the roles of the main array and the auxiliary array are swapped to prepare for the next pass.
5. **Output**: The total inversion count is printed after processing all segments.

This approach efficiently counts inversions in O(n log n) time with O(n) space complexity, making it suitable for large input sizes.