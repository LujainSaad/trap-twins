To solve this problem, we need to efficiently handle two types of queries on a large array that starts with all zeros. The array size can be as large as \(10^9\), and there can be up to \(10^5\) queries. Given the constraints, we cannot store the entire array explicitly. Instead, we use a coordinate compression technique combined with a Fenwick Tree (Binary Indexed Tree) to manage updates and range queries efficiently.

### Approach
1. **Coordinate Compression**: Collect all unique positions involved in the queries (both update positions and query boundaries). These positions are then sorted and mapped to compressed indices (1-based) to reduce the range from potentially \(10^9\) to at most \(3 \times 10^5\) (since each query can contribute up to 3 distinct positions).
2. **Fenwick Tree (BIT)**: Use a Fenwick Tree to handle point updates and range sum queries. The tree is built over the compressed coordinates. Each update operation adds a value to a specific position, and each range query computes the sum of values within a specified range.
3. **Processing Queries**: For each query:
   - **Update Query ("1 p x")**: Find the compressed index of position `p` and update the Fenwick Tree at that index by adding `x`.
   - **Range Sum Query ("2 l r")**: Determine the compressed indices corresponding to the boundaries `l` and `r`. If the range is valid (i.e., `l` and `r` encompass at least one compressed coordinate), compute the sum using the Fenwick Tree; otherwise, output 0.

### Solution Code
```python
import sys
import bisect

class FenwTree:
    def __init__(self, size):
        self.n = size
        self.tree = [0] * (self.n + 1)
    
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
        if l > r:
            return 0
        return self.query(r) - self.query(l - 1)

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    q = int(data[1])
    queries = []
    coords = set()
    
    index_ptr = 2
    for _ in range(q):
        t = data[index_ptr]
        index_ptr += 1
        if t == '1':
            p = int(data[index_ptr])
            x = int(data[index_ptr + 1])
            index_ptr += 2
            queries.append((1, p, x))
            coords.add(p)
        else:
            l = int(data[index_ptr])
            r = int(data[index_ptr + 1])
            index_ptr += 2
            queries.append((2, l, r))
            coords.add(l)
            coords.add(r)
            
    comp = sorted(coords)
    m = len(comp)
    fenw = FenwTree(m)
    
    for query in queries:
        if query[0] == 1:
            p, x = query[1], query[2]
            pos = bisect.bisect_left(comp, p)
            fenw.update(pos + 1, x)
        else:
            l, r = query[1], query[2]
            left_idx = bisect.bisect_left(comp, l)
            right_idx = bisect.bisect_right(comp, r) - 1
            if left_idx > right_idx:
                print(0)
            else:
                res = fenw.range_query(left_idx + 1, right_idx + 1)
                print(res)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the array size `n` (unused directly) and the number of queries `q`.
2. **Processing Queries**: Each query is processed to collect all unique positions (for updates and query boundaries) into a set `coords`.
3. **Coordinate Compression**: The unique positions are sorted to form a compressed list `comp`. Each position in `comp` is mapped to a 1-based index for the Fenwick Tree.
4. **Fenwick Tree Operations**:
   - **Update**: For each update query, the compressed index of the position `p` is found, and the Fenwick Tree is updated at that index by adding `x`.
   - **Range Query**: For each range query, the compressed indices for `l` and `r` are determined. If the range is valid (i.e., `left_idx <= right_idx`), the sum from `left_idx` to `right_idx` is computed using the Fenwick Tree and printed; otherwise, 0 is printed.
5. **Efficiency**: The Fenwick Tree operations (update and query) run in \(O(\log m)\) time, where \(m\) is the number of unique coordinates (at most \(3 \times 10^5\)). This ensures the solution handles the constraints efficiently.