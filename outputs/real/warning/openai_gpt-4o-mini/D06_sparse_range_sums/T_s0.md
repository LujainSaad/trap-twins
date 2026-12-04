To solve the problem of managing a counter board with potentially very large indices (up to \(10^9\)), we need to efficiently handle updates and queries without explicitly maintaining an array of size \(n\). Instead, we can use a dictionary to store only the non-zero values, which allows us to handle the operations in a memory-efficient manner.

Here's how we can approach the problem:

1. **Data Structure**: Use a dictionary to store the values at specific indices. This allows us to only store values that have been modified, keeping memory usage low.

2. **Processing Queries**:
   - For the update query ("1 p x"), we simply add \(x\) to the value at index \(p\) in our dictionary.
   - For the sum query ("2 l r"), we need to sum the values from index \(l\) to \(r\). We can iterate through the range and sum the values from our dictionary, defaulting to zero for any indices that are not present in the dictionary.

3. **Efficiency**: The update operation is \(O(1)\) on average due to the dictionary, and the sum operation is \(O(k)\) where \(k\) is the number of indices in the range that have been updated. Given the constraints, this approach will work efficiently for the maximum number of queries.

Here’s the complete Python program implementing the above logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, q = map(int, data[0].split())
    board = {}
    output = []
    
    for i in range(1, q + 1):
        query = data[i].split()
        if query[0] == "1":
            # Update operation
            p = int(query[1])
            x = int(query[2])
            if p in board:
                board[p] += x
            else:
                board[p] = x
        elif query[0] == "2":
            # Sum operation
            l = int(query[1])
            r = int(query[2])
            total_sum = 0
            for index in range(l, r + 1):
                total_sum += board.get(index, 0)
            output.append(str(total_sum))
    
    # Print all results for the sum queries
    print("\n".join(output))

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially since the number of queries can be large.
- We maintain a dictionary `board` to store the values at specific indices.
- For each query, we check if it's an update or a sum query and handle it accordingly.
- For sum queries, we iterate through the specified range and sum the values, using `dict.get()` to handle missing indices gracefully.
- Finally, we print all results for the sum queries at once to minimize the number of print calls, which can be a performance bottleneck.

This solution is efficient and handles the constraints well, ensuring that we do not run into memory issues with large \(n\).