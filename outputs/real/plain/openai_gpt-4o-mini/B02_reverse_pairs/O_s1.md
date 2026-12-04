To solve the problem of counting the number of pairs (i, j) such that i < j and ai > aj in an array, we can utilize a modified merge sort algorithm. This approach allows us to count inversions efficiently in O(n log n) time, which is suitable given the constraints.

Here's the complete Python program that implements this solution:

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
    temp_arr = [0] * len(arr)
    return merge_sort_and_count(arr, temp_arr, 0, len(arr) - 1)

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
1. **Merge Function**: The `merge_and_count` function merges two halves of the array while counting the inversions. If an element from the right half is smaller than an element from the left half, it means there are several inversions (equal to the number of remaining elements in the left half).

2. **Merge Sort Function**: The `merge_sort_and_count` function recursively divides the array into halves and counts inversions using the merge function.

3. **Count Inversions**: The `count_inversions` function initializes a temporary array and calls the merge sort function to get the total count of inversions.

4. **Main Block**: The program reads input, processes it, and prints the number of inversions.

### Complexity:
- **Time Complexity**: O(n log n) due to the merge sort.
- **Space Complexity**: O(n) for the temporary array used during merging.

This solution efficiently counts the required pairs (i, j) where ai > aj for i < j, adhering to the problem constraints.