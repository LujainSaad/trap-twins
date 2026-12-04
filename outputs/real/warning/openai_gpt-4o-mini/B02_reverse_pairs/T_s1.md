To solve the problem of counting pairs of indices (i, j) such that \( i < j \) and \( a[i] > 2 \cdot a[j] \), we can utilize a more efficient approach than a naive O(n^2) solution. Given the constraints, we need an O(n log n) solution to handle the maximum input size efficiently.

### Approach:
1. **Sorting and Two Pointers**: We can sort the array while keeping track of the original indices. After sorting, we can use a two-pointer technique to count valid pairs.
2. **Iterate through the sorted array**: For each element \( a[i] \) in the sorted array, we will find how many elements \( a[j] \) (where \( j > i \)) satisfy the condition \( a[i] > 2 \cdot a[j] \).
3. **Binary Search**: We can use binary search to find the first index \( j \) such that \( a[j] \) is greater than \( \frac{a[i]}{2} \). All indices from this point onward will not satisfy the condition.

### Implementation:
Here’s the complete Python program that implements the above logic:

```python
def count_pairs(n, arr):
    # Sort the array
    sorted_arr = sorted(arr)
    count = 0
    
    for i in range(n):
        # We need to find the first index j such that sorted_arr[j] > sorted_arr[i] / 2
        target = sorted_arr[i] / 2
        # Binary search for the first index where sorted_arr[j] > target
        low, high = i + 1, n
        while low < high:
            mid = (low + high) // 2
            if sorted_arr[mid] > target:
                high = mid
            else:
                low = mid + 1
        # All indices from low to n-1 are valid j's for the current i
        count += (n - low)
    
    return count

# Read input
import sys
input = sys.stdin.read
data = input().split()
n = int(data[0])
arr = list(map(int, data[1:n+1]))

# Get the result
result = count_pairs(n, arr)

# Print the result
print(result)
```

### Explanation of the Code:
1. **Input Handling**: We read all input at once and split it into a list. The first element is the size of the array, and the rest are the elements of the array.
2. **Sorting**: The array is sorted to facilitate the two-pointer and binary search approach.
3. **Counting Valid Pairs**: For each element in the sorted array, we determine how many subsequent elements satisfy the condition using binary search.
4. **Output**: Finally, we print the count of valid pairs.

### Complexity:
- **Time Complexity**: O(n log n) due to sorting and binary search for each element.
- **Space Complexity**: O(n) for storing the sorted array.

This solution efficiently counts the pairs while adhering to the constraints provided in the problem statement.