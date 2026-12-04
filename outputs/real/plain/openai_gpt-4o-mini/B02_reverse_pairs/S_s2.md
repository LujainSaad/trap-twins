To solve the problem of counting the number of pairs of students where the student on the left is taller than the student on the right, we can utilize a more efficient approach than a simple nested loop. Given the constraints, a direct O(n^2) solution would be too slow, so we will use a modified merge sort algorithm to count inversions, which can be done in O(n log n) time.

An inversion in this context is defined as a pair (i, j) such that i < j and h[i] > h[j]. This directly corresponds to the photographer being unhappy with that pair of students.

Here's how we can implement this in Python:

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

    while i <= mid:
        temp_arr[k] = arr[i]
        i += 1
        k += 1

    while j <= right:
        temp_arr[k] = arr[j]
        j += 1
        k += 1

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

def count_unhappy_pairs(heights):
    n = len(heights)
    temp_arr = [0] * n
    return merge_sort_and_count(heights, temp_arr, 0, n - 1)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    heights = list(map(int, data[1:n+1]))
    
    result = count_unhappy_pairs(heights)
    print(result)
```

### Explanation of the Code:
1. **Merge Sort with Inversion Count**: We implement a merge sort algorithm that counts inversions. The `merge_and_count` function merges two halves of the array while counting how many times elements from the left half are greater than elements from the right half.
  
2. **Counting Unhappy Pairs**: The `count_unhappy_pairs` function initializes the temporary array and calls the merge sort function to get the count of inversions.

3. **Input Handling**: The program reads input from standard input, which includes the number of students and their respective heights.

4. **Output**: Finally, it prints the total number of unhappy pairs.

This approach efficiently counts the pairs in O(n log n) time, making it suitable for the input size constraints.