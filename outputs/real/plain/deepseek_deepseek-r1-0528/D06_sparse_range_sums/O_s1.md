To solve this problem, we need to efficiently handle multiple queries on an array that starts with all zeros. The queries can be of two types: updating a specific element by adding a value or querying the sum of elements in a range. Given the constraints where the number of queries and the array size can be as large as 100,000, a naive approach with linear time for each range query would be too slow. Instead, we use a Binary Indexed Tree (Fenwick Tree) to achieve logarithmic time complexity for both update and range sum queries.

### Approach
1. **Binary Indexed Tree (Fenwick Tree)**: This data structure allows efficient computation of prefix sums and point updates. Each update and query operation runs in O(log n) time, making it suitable for large input sizes.
2. **Initialization**: The array starts with all zeros, so the Fenwick Tree is initialized with zeros.
3. **Handling Queries**:
   - **Update Query (1 p x)**: Add `x` to the element at position `p`. This involves updating the Fenwick Tree at position `p` and all relevant parent nodes.
   - **Range Sum Query (2 l r)**: Compute the sum of elements from `l` to `r` by calculating the difference between the prefix sums at `r` and `l-1`.
4. **Efficiency**: The Fenwick Tree ensures that each update and query operation is handled in O(log n) time, making the overall complexity O(q log n), which is efficient for the given constraints.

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
        data_line = sys.stdin.readline().split()
        if data_line[0] == '1':
            p = int(data_line[1])
            x = int(data_line[2])
            update(p, x)
        else:
            l = int(data_line[1])
            r = int(data_line[2])
            res = query(r) - query(l - 1)
            output_lines.append(str(res))
    
    sys.stdout.write("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The array `tree` is initialized to store the Fenwick Tree structure. The size is `n + 1` to accommodate 1-based indexing.
2. **Update Function (`update`)**: This function adds a value `delta` to the element at position `i` and propagates the update to all relevant parent nodes in the tree by moving to the next index via `i += i & -i`.
3. **Query Function (`query`)**: This function computes the prefix sum from the first element up to position `i` by summing values from the tree while moving to the parent nodes via `i -= i & -i`.
4. **Processing Queries**: For each query:
   - **Update Query**: The `update` function is called to modify the tree.
   - **Range Sum Query**: The sum from `l` to `r` is computed as the difference between the prefix sums at `r` and `l-1` using the `query` function.
5. **Output**: The results of range sum queries are collected in a list and printed at the end to minimize I/O operations, enhancing performance.

This approach efficiently handles the large input sizes by leveraging the logarithmic time complexity of the Fenwick Tree operations, ensuring optimal performance.