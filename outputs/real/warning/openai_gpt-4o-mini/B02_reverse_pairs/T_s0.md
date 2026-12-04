To solve the problem of counting pairs of indices (i, j) such that \( i < j \) and \( a[i] > 2 \cdot a[j] \), we can utilize a more efficient approach than a naive O(n^2) solution. Given the constraints, an O(n log n) approach is more suitable.

### Approach:
1. **Sorting with Two Pointers**: We can sort the array and then use a two-pointer technique to efficiently count the valid pairs.
2. **Iterate through the sorted array**: For each element \( a[i] \), we will find how many elements \( a[j] \) (where \( j > i \)) satisfy the condition \( a[i] > 2 \cdot a[j] \).
3. **Binary Search**: For each \( a[i] \), we can use binary search to quickly find the first index \( j \) such that \( a[j] \) is greater than \( a[i] / 2 \). All indices from this point onward will not satisfy the condition.

### Implementation:
Here's the complete Python program implementing the above approach:

```python
def count_pairs(n, a):
    # Sort the array
    a.sort()
    
    count = 0
    
    # Iterate through each element in the sorted array
    for i in range(n):
        # We need to find the first index j such that a[j] > a[i] / 2
        # We can use binary search for this
        target = a[i] / 2
        
        # Binary search for the first index where a[j] > target
        low, high = i + 1, n
        while low < high:
            mid = (low + high) // 2
            if a[mid] > target:
                high = mid
            else:
                low = mid + 1
        
        # All indices from low to n-1 are valid j's for this i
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
1. **Input Handling**: We read all input at once and split it into manageable parts.
2. **Sorting**: The array is sorted to facilitate the binary search.
3. **Counting Pairs**: For each element in the sorted array, we determine how many subsequent elements satisfy the condition using binary search.
4. **Output**: Finally, we print the count of valid pairs.

### Complexity:
- **Time Complexity**: O(n log n) due to sorting and binary search for each element.
- **Space Complexity**: O(1) additional space (excluding input storage).

This approach efficiently counts the pairs while adhering to the constraints provided.