To solve this problem, we need to efficiently handle two types of operations on an array representing parking meters: updating the coins in a specific meter and querying the total coins in a range of meters. Given the constraints (up to 100,000 operations), a naive approach would be too slow, so we use a Fenwick Tree (Binary Indexed Tree) for efficient point updates and range sum queries.

### Approach
1. **Problem Analysis**: The problem involves processing two types of events:
   - **Update Event ("1 p x")**: Add `x` coins to meter `p` (where `x` can be negative for a refund).
   - **Query Event ("2 l r")**: Compute the total coins in meters from `l` to `r` inclusive.

2. **Intuition**: Since the number of operations can be as high as 100,000, we need an efficient data structure to handle both updates and queries in logarithmic time per operation. The Fenwick Tree is suitable for this purpose because it allows:
   - **Point Update**: Adding a value to a specific index in O(log n) time.
   - **Range Query**: Calculating the sum of values from index `l` to `r` in O(log n) time by computing the difference between prefix sums.

3. **Algorithm Selection**: The Fenwick Tree (BIT) is chosen for its efficiency in handling dynamic range queries and point updates. The tree is built such that each node stores a cumulative sum of a specific range, enabling efficient updates and queries.

4. **Complexity Analysis**:
   - **Initialization**: O(n) to initialize the tree array.
   - **Update Operation**: O(log n) per update.
   - **Query Operation**: O(log n) per query.
   - **Overall Complexity**: O(n + q log n), which is efficient for the given constraints (n and q up to 100,000).

### Solution Code
```python
import sys

def main():
    data = sys.stdin.readline().split()
    n = int(data[0])
    q = int(data[1])
    tree = [0] * (n + 1)
    
    def update(i, delta):
        while i <= n:
            tree[i] += delta
            i += i & -i
            
    def query(i):
        s = 0
        while i:
            s += tree[i]
            i -= i & -i
        return s
            
    output_lines = []
    for _ in range(q):
        event = sys.stdin.readline().split()
        if event[0] == '1':
            p = int(event[1])
            x = int(event[2])
            update(p, x)
        else:
            l = int(event[1])
            r = int(event[2])
            total = query(r) - query(l - 1)
            output_lines.append(str(total))
            
    sys.stdout.write("\n".join(output_lines))

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The Fenwick Tree `tree` is initialized with zeros, sized to accommodate `n` parking meters (1-indexed).
2. **Update Operation (`update` function)**:
   - Adds `delta` (which can be positive or negative) to the meter at index `i`.
   - Propagates the update to relevant parent nodes in the tree by adjusting indices using `i & -i` (the least significant bit).
3. **Query Operation (`query` function)**:
   - Computes the prefix sum from the first meter up to meter `i` by summing values from the tree along the path from `i` to the root.
4. **Handling Events**:
   - For each event:
     - **Update Event**: Calls `update` with the meter index `p` and the value `x`.
     - **Query Event**: Computes the sum from `l` to `r` as `query(r) - query(l-1)` and stores the result.
5. **Output**: Results of all query events are collected and printed at the end for efficiency.

This approach efficiently handles the dynamic updates and range queries using the Fenwick Tree, ensuring optimal performance for large input sizes.