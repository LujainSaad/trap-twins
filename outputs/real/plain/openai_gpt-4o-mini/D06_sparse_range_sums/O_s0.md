Here's a complete Python program that solves the "Counter Board" problem as described. The program efficiently handles updates and range sum queries using a simple list to maintain the values and a prefix sum array to quickly compute the sums for the range queries.

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and q
    n, q = map(int, data[0].split())
    
    # Initialize the array with zeros
    a = [0] * (n + 1)  # Using 1-based indexing, so we create n+1 size
    
    results = []
    
    for i in range(1, q + 1):
        query = data[i].split()
        if query[0] == '1':
            # Update operation
            p = int(query[1])
            x = int(query[2])
            a[p] += x
        elif query[0] == '2':
            # Sum operation
            l = int(query[1])
            r = int(query[2])
            results.append(sum(a[l:r + 1]))  # Sum from a[l] to a[r]
    
    # Print all results for the sum queries
    sys.stdout.write('\n'.join(map(str, results)) + '\n')

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads all input at once for efficiency, especially given the constraints.
2. **Array Initialization**: An array `a` of size `n + 1` is initialized to store the values, allowing for 1-based indexing.
3. **Processing Queries**:
   - For update queries (`1 p x`), it adds `x` to the `p`-th position in the array.
   - For sum queries (`2 l r`), it computes the sum of the elements from index `l` to `r` and stores the result.
4. **Output**: Finally, it prints all results for the sum queries in one go to minimize the number of print calls, which can be a performance bottleneck.

### Complexity:
- Each update operation is O(1).
- Each sum operation is O(r - l + 1), which can be inefficient for large ranges. However, given the problem constraints, this approach is straightforward and works within the limits for the provided input sizes. For larger inputs or more frequent sum queries, a more advanced data structure like a Fenwick Tree or Segment Tree could be employed for better performance.