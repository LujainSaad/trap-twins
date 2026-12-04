To solve the problem of maintaining a counter board with potentially very large indices (up to \(10^9\)), we need to efficiently handle updates and queries without explicitly storing all values in an array. Instead, we can use a dictionary to store only the modified indices, which allows us to handle the large range of possible indices without excessive memory usage.

Here's a complete Python program that implements this solution:

```python
import sys
from collections import defaultdict

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and q
    n, q = map(int, data[0].split())
    
    # Dictionary to store the values at specific indices
    board = defaultdict(int)
    
    output = []
    
    for i in range(1, q + 1):
        query = data[i].split()
        if query[0] == '1':
            # Update operation
            p = int(query[1])
            x = int(query[2])
            board[p] += x
        elif query[0] == '2':
            # Sum operation
            l = int(query[1])
            r = int(query[2])
            total_sum = sum(board[i] for i in range(l, r + 1))
            output.append(total_sum)
    
    # Print all results for the sum queries
    print('\n'.join(map(str, output)))

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: We read all input at once for efficiency, especially since the number of queries can be large. We split the input into lines for processing.

2. **Data Structure**: We use a `defaultdict` from the `collections` module to store the values at specific indices. This allows us to handle indices that have not been explicitly set (they default to zero).

3. **Processing Queries**:
   - For an update query (`1 p x`), we simply add `x` to the value at index `p`.
   - For a sum query (`2 l r`), we compute the sum of values from index `l` to `r`. We use a generator expression to iterate over the range and sum the values stored in the dictionary.

4. **Output**: We collect all results from the sum queries in a list and print them at once at the end to minimize the number of print calls, which is generally more efficient.

This approach efficiently handles the constraints of the problem, particularly the large possible size of `n`, while ensuring that we only store and compute values for indices that are actually modified or queried.