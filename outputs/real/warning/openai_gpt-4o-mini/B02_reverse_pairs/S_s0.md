To solve the problem of counting the number of pairs of students where the student on the left is taller than the student on the right, we can utilize a more efficient approach than a brute-force O(n^2) method. Instead, we will use a modified merge sort algorithm to count inversions, which will allow us to achieve a time complexity of O(n log n).

### Explanation of the Approach:

1. **Understanding Inversions**: An inversion in this context is defined as a pair of indices (i, j) such that i < j and h[i] > h[j]. This directly corresponds to the photographer being unhappy with the arrangement.

2. **Merge Sort for Counting Inversions**: We can adapt the merge sort algorithm to count these inversions while sorting the array. During the merge step, whenever we take an element from the right half (which is smaller), we can count how many elements from the left half are greater than this element. This count gives us the number of inversions for that particular merge operation.

3. **Implementation**: We will implement the merge sort and count inversions during the merging process.

Here is the complete Python program that implements this approach:

```python
def merge_and_count(arr, temp_arr, left, mid, right):
    i = left    # Starting index for left subarray
    j = mid + 1 # Starting index for right subarray
    k = left    # Starting index to be sorted
    inv_count = 0
  
    while i <= mid and j <= right:
        if arr[i] <= arr[j]:
            temp_arr[k] = arr[i]
            i += 1
        else:
            # There are mid - i inversions, because all remaining elements in the left subarray
            # (arr[i], arr[i+1], ..., arr[mid]) are greater than arr[j]
            temp_arr[k] = arr[j]
            inv_count += (mid - i + 1)
            j += 1
        k += 1
  
    # Copy the remaining elements of left subarray, if any
    while i <= mid:
        temp_arr[k] = arr[i]
        i += 1
        k += 1
  
    # Copy the remaining elements of right subarray, if any
    while j <= right:
        temp_arr[k] = arr[j]
        j += 1
        k += 1
  
    # Copy the sorted subarray into Original array
    for i in range(left, right + 1):
        arr[i] = temp_arr[i]
          
    return inv_count

def merge_sort_and_count(arr, temp_arr, left, right):
    inv_count = 0
    if left < right:
        mid = (left + right) // 2
  
        inv_count += merge_sort_and_count(arr, temp_arr, left, mid)
        inv_count += merge_sort_and_count(arr, temp_arr, mid + 1, right)
  
        inv_count += merge_and_count(arr, temp_arr, left, mid, right)
  
    return inv_count

def count_unhappy_pairs(n, heights):
    temp_arr = [0] * n
    return merge_sort_and_count(heights, temp_arr, 0, n - 1)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    heights = list(map(int, data[1:n+1]))
    
    result = count_unhappy_pairs(n, heights)
    print(result)
```

### How to Use the Program:
- The program reads input directly from standard input, which is suitable for competitive programming environments.
- The first line contains the number of students, and the second line contains their heights.
- The output will be the number of unhappy pairs of students.

### Complexity:
- The time complexity of this solution is O(n log n) due to the merge sort, and the space complexity is O(n) for the temporary array used during merging. This is efficient enough given the constraints.