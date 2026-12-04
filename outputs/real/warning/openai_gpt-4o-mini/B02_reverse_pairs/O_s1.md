To solve the problem of counting the number of pairs `(i, j)` such that `i < j` and `a[i] > a[j]`, we can utilize a modified merge sort algorithm. This approach is efficient and works in `O(n log n)` time complexity, which is suitable given the constraints of the problem.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Problem**: We need to count how many times an element at a lower index is greater than an element at a higher index.

2. **Using Merge Sort**: The merge sort algorithm can be adapted to count inversions. An inversion is defined as a pair `(i, j)` such that `i < j` and `a[i] > a[j]`. During the merge step of the merge sort, we can count how many elements from the right half are less than elements from the left half.

3. **Implementation**: We will implement a recursive merge sort function that counts inversions while sorting the array.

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

def count_inversions(arr):
    n = len(arr)
    temp_arr = [0] * n
    return merge_sort_and_count(arr, temp_arr, 0, n - 1)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    
    result = count_inversions(arr)
    print(result)
```

### Explanation of the Code:
- **merge_and_count**: This function merges two halves of the array while counting the inversions.
- **merge_sort_and_count**: This function recursively divides the array and counts inversions in each half.
- **count_inversions**: This function initializes the temporary array and starts the merge sort process.
- The main block reads input, processes the array, and prints the result.

### Complexity:
- **Time Complexity**: `O(n log n)` due to the merge sort.
- **Space Complexity**: `O(n)` for the temporary array used during merging.

This solution efficiently counts the number of pairs `(i, j)` satisfying the given conditions.