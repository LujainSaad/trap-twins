To solve the problem of counting the number of pairs of students where the student on the left is taller than the student on the right, we can utilize a more efficient approach than a simple nested loop, which would be too slow for the upper limits of the input size.

### Approach

1. **Understanding the Problem**: We need to count pairs `(i, j)` such that `i < j` and `h[i] > h[j]`. 

2. **Efficient Counting**: Instead of checking each pair directly, we can use a modified merge sort algorithm. This approach allows us to count inversions in the array, where an inversion is defined as a pair of indices `(i, j)` such that `i < j` and `h[i] > h[j]`.

3. **Merge Sort with Inversion Count**: During the merge step of the merge sort, we can count how many elements from the right half are less than the elements from the left half. This count gives us the number of inversions for those specific elements.

### Implementation

Here's the complete Python program that implements the above approach:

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

### Explanation of the Code

1. **Merge Function**: The `merge_and_count` function merges two halves of the array while counting the inversions.
2. **Merge Sort Function**: The `merge_sort_and_count` function recursively divides the array and counts inversions using the merge function.
3. **Main Function**: The `count_unhappy_pairs` function initializes the temporary array and starts the merge sort process.
4. **Input Handling**: The program reads input from standard input, processes it, and outputs the result.

### Complexity
- **Time Complexity**: O(n log n) due to the merge sort.
- **Space Complexity**: O(n) for the temporary array used during merging.

This solution efficiently counts the number of unhappy pairs of students in the photo.