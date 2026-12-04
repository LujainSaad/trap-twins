To solve the problem of counting the number of pairs of students where the student on the left is taller than the student on the right, we can utilize a more efficient approach than a naive O(n^2) solution. Given the constraints, we need an O(n log n) solution.

### Approach:
1. **Understanding the Problem**: We need to count pairs (i, j) such that i < j and h[i] > h[j]. This means we are looking for inversions in the array of heights.

2. **Using Merge Sort**: One effective way to count inversions is to modify the merge sort algorithm. During the merge step, we can count how many elements from the right half are less than the current element from the left half. This gives us the count of inversions involving that element.

3. **Implementation Steps**:
   - Implement the merge sort algorithm.
   - During the merge step, count how many elements from the right half are less than the current element from the left half.
   - Sum these counts to get the total number of inversions.

Here is the complete Python program implementing this approach:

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

def count_inversions(arr):
    temp_arr = [0] * len(arr)
    return merge_sort_and_count(arr, temp_arr, 0, len(arr) - 1)

def main():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    heights = list(map(int, data[1:n+1]))
    
    result = count_inversions(heights)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- The `merge_and_count` function merges two halves of the array while counting inversions.
- The `merge_sort_and_count` function recursively divides the array and counts inversions in each half.
- The `count_inversions` function initializes the temporary array and starts the merge sort process.
- The `main` function reads input, processes it, and prints the result.

### Complexity:
- The time complexity of this approach is O(n log n), which is efficient enough given the constraints (up to 200,000 students). The space complexity is O(n) due to the temporary array used for merging.