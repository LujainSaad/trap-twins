To solve this problem, we need to efficiently handle two types of queries on an initially zero-filled array: point updates and range sum queries. Given the constraints where the array size and the number of queries can be as large as 100,000, a naive approach would be too slow. Instead, we use a Fenwick Tree (Binary Indexed Tree) to achieve logarithmic time complexity for both update and query operations.

### Approach
1. **Problem Analysis**: The problem involves processing two types of queries:
   - **Update Query ("1 p x")**: Add a value `x` to the element at position `p`.
   - **Range Sum Query ("2 l r")**: Compute the sum of elements from index `l` to `r` inclusive.
   
   The challenge is to handle these operations efficiently for large input sizes.

2. **Intuition**: A Fenwick Tree is chosen for its efficiency in handling point updates and prefix sum queries in logarithmic time. This data structure is particularly suitable because:
   - **Point Update**: Each update operation modifies the tree in logarithmic time.
   - **Prefix Sum Query**: Each prefix sum query is resolved in logarithmic time, and a range sum can be derived from two prefix sums.

3. **Algorithm Selection**: The Fenwick Tree supports:
   - **Initialization**: Create a tree structure with `n+1` elements (1-indexed).
   - **Update Operation**: Adjust the tree by propagating the delta value through affected indices.
   - **Prefix Sum Query**: Compute the sum from the start of the array up to a given index.
   - **Range Query**: Compute the sum between two indices by subtracting prefix sums.

4. **Complexity Analysis**: Both update and query operations run in O(log n) time. With `q` queries, the total time complexity is O(q log n), which is efficient for the given constraints.

### Solution Code
```python
import sys

class Fenw:
    def __init__(self, size):
        self.n = size
        self.tree = [0] * (self.n + 1)
    
    def update(self, index, delta):
        while index <= self.n:
            self.tree[index] += delta
            index += index & -index
            
    def query(self, index):
        s = 0
        while index > 0:
            s += self.tree[index]
            index -= index & -index
        return s
        
    def range_query(self, l, r):
        return self.query(r) - self.query(l - 1)

def main():
    data = sys.stdin.read().split()
    it = iter(data)
    n = int(next(it))
    q = int(next(it))
    fenw = Fenw(n)
    output_lines = []
    
    for _ in range(q):
        typ = next(it)
        if typ == '1':
            p = int(next(it))
            x = int(next(it))
            fenw.update(p, x)
        else:
            l = int(next(it))
            r = int(next(it))
            res = fenw.range_query(l, r)
            output_lines.append(str(res))
            
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The `Fenw` class initializes a tree structure of size `n+1` (1-indexed) with all zeros.
2. **Update Operation**: The `update` method adds a value `x` to the element at position `p` and propagates this change through the tree by updating all affected indices.
3. **Prefix Sum Query**: The `query` method computes the sum of elements from the start of the array up to a given index by traversing the tree.
4. **Range Query**: The `range_query` method computes the sum between two indices by subtracting the prefix sum up to `l-1` from the prefix sum up to `r`.
5. **Main Function**: Reads input, processes each query, and collects results for range queries. Results are printed at the end for efficiency.

This approach efficiently handles the problem constraints by leveraging the Fenwick Tree for logarithmic time operations, ensuring optimal performance even for large inputs.