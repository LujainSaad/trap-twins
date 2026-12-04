
To solve this problem, we need to efficiently handle two types of queries on an initially zero-filled array of size `n`: updating a specific element and querying the sum of elements in a range. Given the constraints where `n` can be as large as \(10^9\) and the number of queries `q` up to \(10^5\), a direct approach using an array of size `n` is infeasible due to memory constraints. Instead, we use a coordinate compression technique combined with a Fenwick Tree (Binary Indexed Tree) to manage the sparse updates and range queries efficiently.

### Approach
1. **Coordinate Compression**: 
   - Collect all distinct positions involved in the queries (both update positions and query boundaries). This reduces the problem size from potentially \(10^9\) to at most \(3 \times 10^5\) (since each query can contribute up to 3 distinct positions).
   - Sort these distinct positions and map each position to a compressed index (1-based for Fenwick Tree operations).

2. **Fenwick Tree (BIT)**:
   - Initialize a Fenwick Tree over the compressed coordinates. The Fenwick Tree supports point updates and range sum queries in logarithmic time.
   - For each update query ("1 p x"), update the corresponding compressed index in the Fenwick Tree by adding `x`.
   - For each range sum query ("2 l r"), determine the compressed indices that fall within the range `[l, r]` using binary search. The sum is then computed as the range query from the first compressed index >= `l` to the last compressed index <= `r`.

### Solution Code
```python
import bisect
import sys

class Fenw:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)
    
    def update(self, index, delta):
        i = index
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i
            
    def query(self, index):
        s = 0
        i = index
        while i:
            s += self.tree[i]
            i -= i & -i
        return s
        
    def range_query(self, l, r):
        if l > r:
            return 0
        return self.query(r) - self.query(l - 1)

def main():
    input = sys.stdin.readline
    n, q = map(int, input().split())
    queries = []
    points = set()
    for _ in range(q):
        parts = input().split()
        op = parts[0]
        if op == '1':
            p = int(parts[1])
            x = int(parts[2])
            queries.append((op, p, x))
            points.add(p)
        else:
            l = int(parts[1])
            r = int(parts[2])
            queries.append((op, l, r))
            points.add(l)
            points.add(r)
    
    comp = sorted(points)
    mapping = {}
    for idx, pos in enumerate(comp):
        mapping[pos] = idx + 1
    
    fenw = Fenw(len(comp))
    output_lines = []
    for query in queries:
        if query[0] == '1':
            _, p, x = query
            idx_fenw = mapping[p]
            fenw.update(idx_fenw, x)
        else:
            _, l, r = query
            low_idx = bisect.bisect_left(comp, l)
            high_idx = bisect.bisect_right(comp, r) - 1
            if low_idx > high_idx:
                output_lines.append("0")
            else:
                total = fenw.range_query(low_idx + 1, high_idx + 1)
                output_lines.append(str(total))
    
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first line contains `n` (size of the array) and `q` (number of queries). Subsequent lines are the queries themselves.
2. **Processing Queries**: 
   - For each query, we determine its type (update or sum query). 
   - For update queries ("1 p x"), we note the position `p` for coordinate compression.
   - For sum queries ("2 l r"), we note the boundaries `l` and `r` for compression.
3. **Coordinate Compression**: All distinct positions from the queries are collected, sorted, and mapped to compressed indices (1-based) to facilitate efficient Fenwick Tree operations.
4. **Fenwick Tree Operations**:
   - **Update**: For each update, the corresponding compressed index is updated in the Fenwick Tree by adding `x`.
   - **Range Query**: For each sum query, we find the compressed indices within `[l, r]` using binary search. The sum is computed as the difference between prefix sums at the high and low compressed indices.
5. **Output**: Results for sum queries are collected and printed at the end.

This approach efficiently handles the large input size by leveraging coordinate compression and the logarithmic time complexity of Fenwick Tree operations, making it suitable for the given constraints.