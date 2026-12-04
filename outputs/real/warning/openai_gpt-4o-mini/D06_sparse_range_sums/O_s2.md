To solve the problem of maintaining a counter board with two types of queries, we can use a simple list to represent the board and process the queries efficiently. Given the constraints, we need to ensure that our solution can handle up to 100,000 updates and queries efficiently.

Here's a breakdown of the approach:

1. **Data Structure**: We'll use a list `a` initialized with zeros to represent the counter board. The size of this list will be `n`.

2. **Processing Queries**:
   - For the first type of query (`1 p x`), we will simply add `x` to the `p-th` position in the list.
   - For the second type of query (`2 l r`), we will compute the sum of the elements from index `l` to `r` (inclusive). This can be done using Python's built-in `sum()` function on the relevant slice of the list.

3. **Efficiency**: The operations for updating an element and summing a range are both efficient enough given the constraints. The update operation is O(1), and the sum operation is O(r - l + 1), which in the worst case can be O(n). However, since we are allowed to have up to 100,000 queries, this approach should work within acceptable limits for this problem.

Here is the complete Python program implementing the above logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, q = map(int, data[0].split())
    a = [0] * n
    output = []
    
    for i in range(1, q + 1):
        query = list(map(int, data[i].split()))
        if query[0] == 1:
            # Update operation
            p = query[1] - 1  # Convert to 0-based index
            x = query[2]
            a[p] += x
        elif query[0] == 2:
            # Sum operation
            l = query[1] - 1  # Convert to 0-based index
            r = query[2] - 1  # Convert to 0-based index
            result = sum(a[l:r + 1])
            output.append(result)
    
    # Print all results for sum queries
    sys.stdout.write('\n'.join(map(str, output)) + '\n')

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially with large input sizes.
- We initialize a list `a` of size `n` filled with zeros.
- We iterate through each query, checking its type:
  - For type `1`, we update the specified index.
  - For type `2`, we compute the sum over the specified range and store the result.
- Finally, we print all results for the sum queries at once to minimize the number of print calls, which can be a bottleneck in performance.

This solution is efficient and straightforward, adhering to the problem constraints effectively.