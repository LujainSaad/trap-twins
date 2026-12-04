This problem is a classic **Range Sum Query with Point Updates** problem, but with a twist: the array size is extremely large (up to \(10^9\)) while the number of queries is moderate (up to \(10^5\)). 

### Key Differences from the Classic Problem:
1. **Huge Array Size**: 
   - Classic: Array size is manageable (e.g., \(10^6\)) and can be stored explicitly.
   - This Version: Array size is \(10^9\), making explicit storage impossible. Requires sparse handling via coordinate compression.

2. **Sparse Operations**:
   - Classic: All indices might be accessed or updated.
   - This Version: Only indices involved in queries (update positions or query boundaries) are relevant. Unaccessed indices remain zero.

3. **Coordinate Compression**:
   - Classic: Not needed since the entire array is stored.
   - This Version: Essential to map sparse indices to a dense range (at most \(3 \times 10^5\) indices for \(10^5\) queries).

4. **Handling Range Queries**:
   - Classic: Range boundaries always map directly to stored indices.
   - This Version: Range boundaries must be mapped to compressed indices. If no compressed indices fall within the range, the sum is zero.

### Solution Approach:
1. **Coordinate Compression**: Collect all unique positions from updates and query boundaries. Sort and map them to compressed indices.
2. **Fenwick Tree (Binary Indexed Tree)**:
   - Efficiently handle point updates and range sum queries on compressed indices.
   - Update: Add value \(x\) to the compressed index of position \(p\).
   - Query: Sum values in the compressed range \([l, r]\) by mapping boundaries to compressed indices.

### Solution Code:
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

### Explanation:
1. **Reading Input**: The input is read all at once for efficiency. The first two values are \(n\) (array size) and \(q\) (number of queries).
2. **Processing Queries**: Each query is parsed, and all unique positions (from updates and query boundaries) are stored in a set `coords`.
3. **Coordinate Compression**: The unique positions are sorted into a list `comp`, which maps each position to a compressed index (1-based for Fenwick Tree).
4. **Fenwick Tree Operations**:
   - **Update ("1 p x")**: The compressed index of \(p\) is found using binary search. The Fenwick Tree is updated at this index by adding \(x\).
   - **Range Query ("2 l r")**: The compressed indices for \(l\) (first index \(\geq l\)) and \(r\) (last index \(\leq r\)) are computed. If no indices fall in \([l, r]\), output 0. Otherwise, the sum over the compressed range is computed and printed.
5. **Efficiency**: Each update and query operation runs in \(O(\log m)\) time, where \(m\) is the number of unique coordinates (at most \(3 \times 10^5\)), making the solution efficient for large \(n\).