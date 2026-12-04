To solve the problem of counting pairs of indices (i, j) such that i < j and ai > 2 * aj, we can utilize a more efficient approach than a simple nested loop, which would be too slow for the upper limits of the input size.

### Approach:
1. **Sorting and Two-Pointer Technique**: 
   - First, we will sort the array while keeping track of the original indices.
   - For each element in the sorted array, we will use a two-pointer technique to find how many elements to the right of the current element satisfy the condition `ai > 2 * aj`.
   - This is efficient because once we sort the array, for a given element, all subsequent elements are greater than or equal to it, allowing us to quickly find the valid pairs.

### Implementation:
Here is the complete Python program that implements the above logic:

```python
def count_out_of_order_pairs(n, arr):
    # Sort the array while keeping track of original indices
    sorted_arr = sorted(arr)
    count = 0
    
    # Two-pointer technique
    for i in range(n):
        # We want to find the first index j such that sorted_arr[i] > 2 * sorted_arr[j]
        # Start j from i + 1
        j = i + 1
        while j < n and sorted_arr[i] > 2 * sorted_arr[j]:
            j += 1
        # All indices from i + 1 to j - 1 are valid
        count += (j - (i + 1))
    
    return count

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
arr = list(map(int, data[1:n+1]))

# Get the result
result = count_out_of_order_pairs(n, arr)

# Print the result
print(result)
```

### Explanation of the Code:
1. **Input Handling**: The program reads all input at once and splits it into manageable parts. The first part is the size of the array, and the rest are the elements of the array.
2. **Sorting**: The array is sorted to facilitate the two-pointer search.
3. **Counting Valid Pairs**: For each element in the sorted array, we look for how many subsequent elements satisfy the condition. The inner while loop increments `j` until the condition fails, and we count how many valid `j` indices exist for each `i`.
4. **Output**: Finally, the count of valid pairs is printed.

### Complexity:
- **Time Complexity**: O(n log n) due to sorting, and O(n) for the two-pointer traversal, leading to an overall complexity of O(n log n).
- **Space Complexity**: O(n) for storing the sorted array.

This approach efficiently counts the required pairs while adhering to the problem constraints.