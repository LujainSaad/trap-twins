To solve this problem, we need to efficiently handle two types of operations on an array representing parking meters: updating the coins in a specific meter and querying the total coins in a range of meters. Given the constraints (up to 100,000 operations), a naive approach would be too slow. Instead, we use a Fenwick Tree (Binary Indexed Tree) to achieve logarithmic time complexity for both updates and queries.

### Approach
1. **Problem Analysis**: The problem involves two operations:
   - **Update (Type 1)**: Add (or subtract) coins to a specific parking meter.
   - **Query (Type 2)**: Calculate the total coins in a range of parking meters from `l` to `r`.
   
2. **Intuition**: For large input sizes (up to 100,000 operations), a Fenwick Tree is suitable because it allows both point updates and range sum queries in O(log n) time per operation.

3. **Algorithm Selection**: The Fenwick Tree is chosen for its efficiency and simplicity. It supports:
   - **Point Update**: Incrementally update a specific index and propagate the change to relevant indices.
   - **Prefix Sum Query**: Compute the sum of elements from the start of the array up to a given index. The sum over a range `[l, r]` is derived as `prefix[r] - prefix[l-1]`.

4. **Complexity Analysis**: Both update and query operations in the Fenwick Tree run in O(log n) time. With `q` operations, the total time complexity is O(q log n), which is efficient for the given constraints.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    q = int(data[1])
    fenw = [0] * (n + 1)
    
    def update(i, delta):
        while i <= n:
            fenw[i] += delta
            i += i & -i
            
    def query(i):
        s = 0
        while i > 0:
            s += fenw[i]
            i -= i & -i
        return s
        
    index = 2
    output_lines = []
    for _ in range(q):
        event_type = data[index]
        index += 1
        if event_type == '1':
            p = int(data[index])
            x = int(data[index + 1])
            index += 2
            update(p, x)
        else:
            l = int(data[index])
            r = int(data[index + 1])
            index += 2
            total = query(r) - query(l - 1)
            output_lines.append(str(total))
            
    sys.stdout.write("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The program reads the number of parking spots `n` and the number of events `q`. It initializes a Fenwick Tree (`fenw`) of size `n + 1` (1-indexed).
2. **Update Operation**: The `update` function adds a value `x` to the meter at position `p` and propagates the change to relevant indices in the Fenwick Tree.
3. **Query Operation**: The `query` function computes the prefix sum up to index `i`. For a range query `[l, r]`, the result is obtained by `query(r) - query(l-1)`.
4. **Processing Events**: The program processes each event:
   - For an update event (`1 p x`), it updates the Fenwick Tree.
   - For a query event (`2 l r`), it computes the sum of meters from `l` to `r` and stores the result.
5. **Output**: After processing all events, the results of the queries are printed.

This approach efficiently handles the operations using the Fenwick Tree, ensuring optimal performance for large input sizes.