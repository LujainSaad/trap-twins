To solve the problem of maintaining a counter board with potentially very large indices (up to \(10^9\)), we can utilize a dictionary to efficiently store and update the values at specific indices. This approach allows us to handle the sparse nature of updates without allocating a massive array.

Here's a complete Python program that implements the required functionality:

```python
import sys
from collections import defaultdict

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and q
    n, q = map(int, data[0].split())
    
    # Dictionary to store the values at specific indices
    counter = defaultdict(int)
    
    results = []
    
    # Process each query
    for i in range(1, q + 1):
        query = data[i].split()
        if query[0] == '1':
            # Update operation
            p = int(query[1])
            x = int(query[2])
            counter[p] += x
        elif query[0] == '2':
            # Sum operation
            l = int(query[1])
            r = int(query[2])
            total_sum = sum(counter[i] for i in range(l, r + 1))
            results.append(total_sum)
    
    # Print all results for sum queries
    sys.stdout.write('\n'.join(map(str, results)) + '\n')

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once for efficiency, especially since the number of queries can be large.

2. **Data Structure**: A `defaultdict` from the `collections` module is used to store the values at specific indices. This allows us to handle updates without initializing a large array.

3. **Processing Queries**:
   - For update queries (`1 p x`), we simply add `x` to the value at index `p`.
   - For sum queries (`2 l r`), we compute the sum of values from index `l` to `r` by iterating through that range and summing the values stored in the `counter` dictionary.

4. **Output**: The results of the sum queries are collected in a list and printed at once at the end to minimize the number of I/O operations.

### Performance:
- The program efficiently handles updates and queries due to the use of a dictionary, which provides average O(1) time complexity for updates and O(k) for sum queries where \(k\) is the number of indices in the range \([l, r]\). Given the constraints, this approach is feasible and efficient for the problem at hand.