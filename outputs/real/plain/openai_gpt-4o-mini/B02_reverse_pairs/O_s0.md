To solve the problem of counting the number of pairs (i, j) such that i < j and ai > aj in an array, we can utilize a modified merge sort algorithm. This approach is efficient and operates in O(n log n) time complexity, which is suitable given the constraints (up to 200,000 elements).

Here's how the algorithm works:
1. We will implement a merge sort that counts inversions during the merge step.
2. An inversion is defined as a pair (i, j) such that i < j and ai > aj, which is exactly what we need to count.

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
1. **merge_and_count**: This function merges two halves of the array while counting the inversions. It compares elements from the left and right halves and counts how many elements in the left half are greater than the current element in the right half.
2. **merge_sort_and_count**: This function recursively divides the array into halves and counts inversions using the merge function.
3. **count_inversions**: This is a helper function that initializes the temporary array and starts the merge sort process.
4. **Main Block**: It reads input, processes the array, and prints the number of inversions.

This program efficiently counts the number of out-of-order pairs in the input array.