To solve the problem of counting pairs of indices `(i, j)` such that `i < j` and `ai > 2 * aj`, we can use a more efficient approach than the naive O(n^2) method. Given the constraints, an O(n log n) solution is more appropriate.

The strategy involves:
1. Sorting the array while keeping track of the original indices.
2. Using a two-pointer technique to efficiently count valid pairs.

Here's a complete Python program that implements this solution:

```python
def count_pairs(n, arr):
    # Create a list of tuples (value, index)
    indexed_arr = [(arr[i], i) for i in range(n)]
    # Sort based on the values
    indexed_arr.sort()
    
    count = 0
    j = 0
    
    # Iterate over each element in the sorted array
    for i in range(n):
        # Move j to find the first element that satisfies the condition
        while j < n and indexed_arr[i][0] > 2 * indexed_arr[j][0]:
            j += 1
        # Count valid pairs (i, j) where i < j
        count += j - (i + 1)  # j is the first index where condition fails, so valid pairs are from (i+1) to (j-1)
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    
    result = count_pairs(n, arr)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into manageable parts. The first part is the size of the array, and the rest are the elements of the array.
2. **Indexing and Sorting**: We create a list of tuples where each tuple contains the value and its original index. This allows us to sort the values while still being able to reference their original positions.
3. **Two-Pointer Technique**: For each element in the sorted array, we use a pointer `j` to find how many subsequent elements satisfy the condition `ai > 2 * aj`. The pointer `j` moves forward until the condition fails.
4. **Counting Valid Pairs**: For each valid `i`, the number of valid `j` indices is `j - (i + 1)`, which gives the count of pairs `(i, j)` where `i < j`.
5. **Output**: Finally, the result is printed.

This approach efficiently counts the pairs in O(n log n) time due to the sorting step, followed by a linear scan with the two-pointer technique.