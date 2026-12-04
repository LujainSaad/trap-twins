To solve the problem of counting the number of pairs `(i, j)` such that `i < j` and `a[i] > a[j]`, we can utilize a modified merge sort algorithm. This approach is efficient and works in `O(n log n)` time complexity, which is suitable given the constraints of the problem.

The idea is to count the inversions in the array while performing the merge operation of the merge sort. An inversion is defined as a pair `(i, j)` such that `i < j` and `a[i] > a[j]`. 

Here's a complete Python program that implements this approach:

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

# Main function to read input and output the result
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
1. **Merge Function**: The `merge_and_count` function merges two halves of the array while counting the inversions. If an element from the right half is smaller than an element from the left half, it means that all remaining elements in the left half form inversions with this element.

2. **Merge Sort Function**: The `merge_sort_and_count` function recursively divides the array into halves and counts the inversions in each half and during the merge step.

3. **Count Inversions Function**: The `count_inversions` function initializes a temporary array and starts the merge sort process.

4. **Main Execution**: The program reads input, processes it, and prints the number of inversions.

This solution efficiently counts the required pairs in the array while adhering to the constraints provided.