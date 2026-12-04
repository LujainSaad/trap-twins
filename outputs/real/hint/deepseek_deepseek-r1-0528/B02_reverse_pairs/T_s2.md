
To solve this problem, we need to count the number of pairs of indices (i, j) in an array such that i < j and the element at index i is greater than twice the element at index j. The solution involves efficiently processing the array to count these pairs without resorting to a brute-force approach, which would be computationally expensive for large inputs.

### Approach
1. **Divide and Conquer with Merge Sort**: The solution leverages a modified merge sort algorithm to count the valid pairs during the merging phase. This approach is efficient because it breaks the problem into smaller subproblems, solves them recursively, and combines the results while counting the valid pairs across the divided segments.
2. **Counting Valid Pairs During Merge**: During the merge step of the sort, for each element in the left segment, we count how many elements in the right segment satisfy the condition \( \text{left}[i] > 2 \times \text{right}[j] \). This is done using a two-pointer technique that efficiently traverses both segments in linear time.
3. **Iterative Merge Sort**: To avoid recursion depth issues with large inputs, an iterative bottom-up merge sort is used. This method processes the array in increasing chunk sizes, merging adjacent chunks while counting valid pairs between them.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    if n == 0:
        print(0)
        return
    arr = list(map(int, data[1:1+n]))
    temp_arr = [0] * n
    total_count = 0
    width = 1
    while width < n:
        for start in range(0, n, 2 * width):
            mid = min(start + width, n)
            end = min(start + 2 * width, n)
            j = mid
            for i in range(start, mid):
                while j < end and 2 * arr[j] < arr[i]:
                    j += 1
                total_count += j - mid
            i_ptr = start
            j_ptr = mid
            k = start
            while i_ptr < mid and j_ptr < end:
                if arr[i_ptr] <= arr[j_ptr]:
                    temp_arr[k] = arr[i_ptr]
                    i_ptr += 1
                else:
                    temp_arr[k] = arr[j_ptr]
                    j_ptr += 1
                k += 1
            while i_ptr < mid:
                temp_arr[k] = arr[i_ptr]
                i_ptr += 1
                k += 1
            while j_ptr < end:
                temp_arr[k] = arr[j_ptr]
                j_ptr += 1
                k += 1
            arr[start:end] = temp_arr[start:end]
        width *= 2
    print(total_count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first value is the number of elements \( n \) and the subsequent values form the array.
2. **Initial Checks**: If the array is empty, the result is 0 since no pairs can exist.
3. **Iterative Merge Sort**: The algorithm processes the array in chunks of increasing sizes (starting with size 1). For each chunk size, it processes adjacent chunks:
   - **Counting Valid Pairs**: For each element in the left chunk, it counts elements in the right chunk that satisfy \( \text{left}[i] > 2 \times \text{right}[j] \) using a while loop to efficiently traverse the right chunk.
   - **Merging Chunks**: The left and right chunks are merged into a sorted segment using a temporary array, which is then copied back to the original array.
4. **Output Result**: After processing all chunk sizes, the total count of valid pairs is printed.

This approach efficiently counts the valid pairs in \( O(n \log n) \) time by leveraging the properties of merge sort and the two-pointer technique, making it suitable for large input sizes.