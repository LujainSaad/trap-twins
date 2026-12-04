To solve this problem, we need to efficiently handle multiple queries on an array that starts with all zeros. The queries include point updates and range sum queries. Given the constraints (n and q up to 10^5), a naive approach with O(n) per query would be too slow. Instead, we use a Fenwick Tree (Binary Indexed Tree) to achieve O(log n) time complexity for both updates and queries.

### Approach
1. **Problem Analysis**: The problem involves processing two types of queries on an initially zero-filled array:
   - **Update Query ("1 p x")**: Add a value `x` to the element at position `p`.
   - **Range Sum Query ("2 l r")**: Compute the sum of elements from index `l` to `r` inclusive.
   
2. **Intuition**: For efficient range sum queries and point updates, a Fenwick Tree is suitable because it allows both operations in logarithmic time. This is crucial given the problem constraints.

3. **Algorithm Selection**: The Fenwick Tree supports:
   - **update(index, delta)**: Adds `delta` to the element at `index` and propagates the change to relevant tree nodes.
   - **query(index)**: Computes the prefix sum from the start of the array up to `index`.
   - **range_query(l, r)**: Computes the sum from `l` to `r` using `query(r) - query(l-1)`.

4. **Complexity Analysis**:
   - **Initialization**: O(n) time to set up the Fenwick Tree.
   - **Update and Query Operations**: Each operation takes O(log n) time.
   - **Overall Complexity**: O(n + q log n), which is efficient for the given constraints.

### Solution Code
```python
import sys

class Fenw:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)
    
    def update(self, index, delta):
        while index <= self.n:
            self.tree[index] += delta
            index += index & -index
            
    def query(self, index):
        s = 0
        while index:
            s += self.tree[index]
            index -= index & -index
        return s
        
    def range_query(self, l, r):
        return self.query(r) - self.query(l - 1)

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    q = int(data[1])
    fenw = Fenw(n)
    index = 2
    output_lines = []
    for _ in range(q):
        t = data[index]; index += 1
        if t == '1':
            p = int(data[index]); index += 1
            x = int(data[index]); index += 1
            fenw.update(p, x)
        else:
            l = int(data[index]); index += 1
            r = int(data[index]); index += 1
            res = fenw.range_query(l, r)
            output_lines.append(str(res))
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The `Fenw` class initializes a Fenwick Tree of size `n+1` (1-indexed) with all zeros.
2. **Update Operation**: The `update` method adds a value `x` to the element at position `p` and propagates the change to all affected nodes in the tree by leveraging the least significant bit (LSB) for efficient traversal.
3. **Query Operations**:
   - `query(index)`: Computes the prefix sum from the start of the array up to `index` by summing values from all relevant nodes.
   - `range_query(l, r)`: Computes the sum from `l` to `r` by subtracting the prefix sum up to `l-1` from the prefix sum up to `r`.
4. **Main Function**: Reads input, processes each query, and outputs results for range sum queries. The Fenwick Tree efficiently handles each update and query in logarithmic time, making the solution scalable for large inputs.