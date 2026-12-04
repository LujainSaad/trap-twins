To solve the problem of counting pairs of indices `(i, j)` such that `i < j` and `a[i] > 2 * a[j]`, we can utilize a more efficient approach than a naive O(n^2) solution. Given the constraints, we need a solution that operates in O(n log n) time complexity.

### Approach:
1. **Sorting and Two Pointers**: We can sort the array and use a two-pointer technique to efficiently count valid pairs.
2. **Iterate through the sorted array**: For each element `a[i]`, we will find how many elements `a[j]` (where `j > i`) satisfy the condition `a[i] > 2 * a[j]`.
3. **Binary Search**: We can use binary search to quickly find the first index `j` such that `a[j]` is greater than `a[i] / 2`. All indices from this point to the end of the array will not satisfy the condition.

### Implementation:
Here's the complete Python program that implements the above approach:

```python
def count_pairs(n, a):
    # Sort the array
    a.sort()
    
    count = 0
    
    for i in range(n):
        # We want to find the first index j such that a[j] > a[i] / 2
        # We can use binary search for this
        low, high = i + 1, n  # j must be greater than i
        while low < high:
            mid = (low + high) // 2
            if a[mid] > a[i] / 2:
                high = mid  # search in the left half
            else:
                low = mid + 1  # search in the right half
        
        # All indices from low to n-1 are valid j's
        count += (n - low)
    
    return count

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
a = list(map(int, data[1:n+1]))

# Get the result
result = count_pairs(n, a)

# Print the result
print(result)
```

### Explanation of the Code:
1. **Input Handling**: We read all input at once for efficiency, especially for large inputs.
2. **Sorting**: The array `a` is sorted to facilitate the two-pointer technique.
3. **Counting Valid Pairs**:
   - For each element `a[i]`, we perform a binary search to find the first index `j` such that `a[j] > a[i] / 2`.
   - The count of valid pairs for each `i` is then the number of elements from `j` to the end of the array.
4. **Output**: Finally, we print the total count of valid pairs.

This solution efficiently counts the pairs in O(n log n) time due to the sorting and binary search operations, making it suitable for the input size constraints.