To solve this problem, we need to efficiently handle multiple queries on an array that starts with all zeros. The queries can be of two types: updating a specific element by adding a value or querying the sum of elements in a range. Given the constraints (n and q up to 10^5), a naive approach would be too slow, so we use a Fenwick Tree (Binary Indexed Tree) for efficient point updates and range sum queries.

### Approach
1. **Problem Analysis**: The problem involves processing two types of queries on an initially zero-filled array:
   - **Update Query (1 p x)**: Add `x` to the element at position `p`.
   - **Sum Query (2 l r)**: Compute the sum of elements from index `l` to `r` inclusive.
   
2. **Intuition**: For large input sizes, a Fenwick Tree is suitable because it allows both point updates and range sum queries in logarithmic time (O(log n) per operation). This ensures the solution is efficient enough for the given constraints.

3. **Algorithm Selection**: 
   - **Fenwick Tree (Binary Indexed Tree)**: This data structure supports:
     - **Point Update**: Adding a value to a specific index in O(log n) time.
     - **Prefix Sum Query**: Computing the sum of elements from the start up to a given index in O(log n) time. The range sum from `l` to `r` can then be derived as `prefix_sum(r) - prefix_sum(l-1)`.

4. **Complexity Analysis**:
   - **Initialization**: O(n) to set up the Fenwick Tree.
   - **Query Processing**: Each query (update or sum) is processed in O(log n) time. With q queries, the total time complexity is O(q log n).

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
        t = data[index]; index += 1
        if t == '1':
            p = int(data[index]); index += 1
            x = int(data[index]); index += 1
            update(p, x)
        else:
            l = int(data[index]); index += 1
            r = int(data[index]); index += 1
            res = query(r) - query(l - 1)
            output_lines.append(str(res))
            
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints.
2. **Fenwick Tree Setup**: The tree is initialized as a list of zeros with size `n+1` (1-indexed).
3. **Update Function**: 
   - `update(i, delta)` adds `delta` to the element at position `i` and propagates the change to relevant tree nodes using bitwise operations for efficiency.
4. **Query Function**:
   - `query(i)` computes the prefix sum from index 1 to `i` by traversing the tree.
5. **Processing Queries**:
   - For each "1 p x" query, update the tree at position `p` by `x`.
   - For each "2 l r" query, compute the range sum as `query(r) - query(l-1)` and store the result.
6. **Output**: Results for all sum queries are collected and printed at the end to minimize I/O operations, which is crucial for handling large input sizes efficiently.

This approach ensures that both update and sum operations are handled in logarithmic time, making the solution scalable for large inputs.