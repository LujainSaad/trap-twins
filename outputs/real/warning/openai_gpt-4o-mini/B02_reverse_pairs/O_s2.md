To solve the problem of counting the number of pairs (i, j) such that i < j and ai > aj, we can utilize a modified merge sort algorithm. This approach is efficient and works in O(n log n) time complexity, which is suitable given the constraints (up to 200,000 elements).

The idea is to count the inversions in the array while performing the merge sort. An inversion is defined as a pair (i, j) such that i < j and ai > aj. During the merge step of the merge sort, we can count how many elements from the right half of the array are less than the elements from the left half, which directly gives us the count of inversions.

Here's the complete Python program implementing this approach:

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
            # There are mid - i inversions, because all elements left to i in the left subarray
            # are greater than arr[j]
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

def count_inversions(arr):
    temp_arr = [0] * len(arr)
    return merge_sort_and_count(arr, temp_arr, 0, len(arr) - 1)

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
arr = list(map(int, data[1:n+1]))

# Count inversions
result = count_inversions(arr)

# Print the result
print(result)
```

### Explanation:
1. **Merge Sort**: The `merge_sort_and_count` function recursively divides the array into halves until it reaches single elements.
2. **Merge and Count**: The `merge_and_count` function merges two halves while counting the inversions. If an element from the right half is less than an element from the left half, it means all remaining elements in the left half form inversions with this element.
3. **Input Handling**: The program reads the input directly from standard input, which is suitable for competitive programming.
4. **Output**: Finally, it prints the total count of inversions.

This approach ensures that we efficiently count the pairs (i, j) with the required condition while maintaining a manageable time complexity.