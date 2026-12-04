To solve the problem of counting the number of unhappy pairs of students based on their heights, we can utilize a more efficient approach than a simple nested loop, which would be too slow for the upper limit of the input size.

### Problem Breakdown:
1. We need to count pairs `(i, j)` such that `i < j` and `h[i] > h[j]`.
2. A naive approach would involve checking every possible pair, leading to a time complexity of O(n^2), which is infeasible for `n` up to 200,000.
3. Instead, we can use a modified merge sort algorithm to count inversions, which is a well-known technique for this type of problem. An inversion in this context corresponds to an unhappy pair.

### Merge Sort Approach:
- During the merge step of the merge sort, we can count how many elements from the right half are less than elements from the left half. This gives us the count of unhappy pairs for those specific elements.
- The overall time complexity of this approach is O(n log n), which is efficient enough for our input limits.

### Implementation:
Here's the complete Python program that implements this logic:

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

### Explanation of the Code:
- We define a `merge_and_count` function that merges two halves of the array while counting inversions.
- The `merge_sort_and_count` function recursively sorts the array and counts inversions.
- The `count_unhappy_pairs` function initializes the temporary array and starts the merge sort process.
- Finally, we read input, process it, and print the result.

This program efficiently counts the number of unhappy pairs of students based on their heights using the merge sort technique.