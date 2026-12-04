To solve the problem of counting pairs of indices (i, j) such that i < j and ai > 2 * aj, we can utilize a more efficient approach than a brute-force O(n^2) solution. Given the constraints, an O(n log n) solution is more suitable.

The strategy involves:
1. Sorting the array while keeping track of the original indices.
2. Using a two-pointer technique to efficiently count valid pairs.

Here's the complete Python program that implements this logic:

```python
def count_out_of_order_pairs(n, arr):
    # Create a list of tuples (value, index) and sort it based on values
    indexed_arr = sorted((value, index) for index, value in enumerate(arr))
    
    count = 0
    j = 0
    
    # Iterate through the sorted array
    for i in range(n):
        # Move j to find the first element where value at i is not greater than 2 * value at j
        while j < n and indexed_arr[i][0] > 2 * indexed_arr[j][0]:
            j += 1
        # All indices from i+1 to j-1 are valid pairs with index i
        count += (j - (i + 1))
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    
    result = count_out_of_order_pairs(n, arr)
    print(result)
```

### Explanation of the Code:
1. **Input Handling**: The program reads from standard input and splits the input into manageable parts. The first part is the number of elements, and the rest are the elements of the array.
  
2. **Sorting**: We create a list of tuples containing each element and its original index, then sort this list based on the values. This allows us to efficiently find pairs.

3. **Two-Pointer Technique**: We use two pointers:
   - `i` iterates over the sorted array.
   - `j` finds the first index where the condition `indexed_arr[i][0] > 2 * indexed_arr[j][0]` no longer holds. This means all indices from `i + 1` to `j - 1` are valid pairs with index `i`.

4. **Counting Valid Pairs**: For each `i`, the number of valid pairs is simply `j - (i + 1)`, which we add to our total count.

5. **Output**: Finally, we print the total count of valid pairs.

This approach ensures that we efficiently count the pairs in O(n log n) time due to sorting and linear traversal, making it suitable for the input size constraints.