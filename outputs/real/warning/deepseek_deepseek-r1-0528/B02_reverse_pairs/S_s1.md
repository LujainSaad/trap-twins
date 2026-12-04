To solve this problem, we need to count the number of inversions in an array where an inversion is defined as a pair of indices (i, j) such that i < j and the element at i is strictly greater than the element at j. Given the constraints (n can be as large as 200,000), a brute-force approach with O(n^2) time complexity is infeasible. Instead, we use an efficient O(n log n) approach based on the merge sort algorithm.

### Approach
1. **Problem Analysis**: The problem requires counting all pairs (i, j) where i < j and arr[i] > arr[j]. This is a classic inversion count problem.
2. **Algorithm Selection**: We use a modified merge sort algorithm to count inversions during the merging process. The key insight is that during the merge step, whenever an element from the right half is placed before elements in the left half, it forms inversions with all remaining elements in the left half.
3. **Complexity Analysis**: The merge sort algorithm runs in O(n log n) time and uses O(n) auxiliary space, which is efficient for the given constraints.
4. **Implementation**: The iterative version of merge sort is used to avoid recursion depth issues and optimize space usage. The algorithm processes the array in passes, doubling the segment size each time, and counts inversions during each merge step.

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
        
    temp = [0] * n
    A = arr
    B = temp
    inv_count = 0
    width = 1
    
    while width < n:
        for i in range(0, n, 2 * width):
            left_start = i
            mid = min(i + width, n)
            right_end = min(i + 2 * width, n)
            
            p1 = left_start
            p2 = mid
            p = left_start
            
            while p1 < mid and p2 < right_end:
                if A[p1] <= A[p2]:
                    B[p] = A[p1]
                    p1 += 1
                    p += 1
                else:
                    B[p] = A[p2]
                    p2 += 1
                    p += 1
                    inv_count += mid - p1
                    
            while p1 < mid:
                B[p] = A[p1]
                p1 += 1
                p += 1
                
            while p2 < right_end:
                B[p] = A[p2]
                p2 += 1
                p += 1
                
        A, B = B, A
        width *= 2
        
    print(inv_count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Initial Checks**: If the array is empty, the inversion count is trivially zero.
3. **Merge Sort Setup**: Two arrays, `A` (original array) and `B` (temporary array), are initialized. The inversion count starts at zero.
4. **Iterative Merge Sort**: The algorithm processes the array in segments of increasing sizes (starting with size 1). For each segment:
   - **Segmentation**: The current segment is divided into left and right halves.
   - **Merging and Counting Inversions**: During merging, if an element from the right half is smaller than an element in the left half, it is placed first, and the remaining elements in the left half contribute to the inversion count.
5. **Swapping Arrays**: After processing each segment size, the roles of `A` and `B` are swapped to prepare for the next pass.
6. **Output**: The total inversion count is printed after processing all segment sizes.

This approach efficiently counts inversions in O(n log n) time, making it suitable for large input sizes.