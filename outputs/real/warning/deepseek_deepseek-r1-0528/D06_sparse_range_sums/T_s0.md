
To solve this problem, we need to efficiently handle two types of queries on an initially zero-filled array of size `n`: point updates and range sum queries. Given the constraints where `n` can be as large as \(10^9\) and the number of queries `q` can be up to \(10^5\), a direct approach using an array of size `n` is infeasible due to memory limitations. Instead, we use a coordinate compression technique combined with a Fenwick Tree (Binary Indexed Tree) to manage the sparse updates and queries efficiently.

### Approach
1. **Coordinate Compression**: 
   - Collect all distinct positions involved in the queries (both update positions and query endpoints).
   - Sort these positions and map each to a compressed index (1-based) to reduce the range from potentially \(10^9\) to at most \(3 \times 10^5\) (since each query can contribute up to 3 distinct positions).

2. **Fenwick Tree (BIT)**:
   - Initialize a Fenwick Tree over the compressed coordinates to support efficient point updates and prefix sum queries.
   - The Fenwick Tree allows each update and query to be processed in \(O(\log m)\) time, where `m` is the number of distinct positions.

3. **Processing Queries**:
   - For each update query ("1 p x"), update the Fenwick Tree at the compressed index of `p` by adding `x`.
   - For each range sum query ("2 l r"), compute the sum as the difference between the prefix sums at the compressed indices of `r` and `l-1`.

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
        while index:
            s += self.tree[index]
            index -= index & -index
        return s

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    q = int(data[1])
    queries = []
    positions = set()
    
    idx_ptr = 2
    for _ in range(q):
        t = data[idx_ptr]
        idx_ptr += 1
        if t == '1':
            p = int(data[idx_ptr])
            x = int(data[idx_ptr + 1])
            idx_ptr += 2
            queries.append((1, p, x))
            positions.add(p)
        else:
            l = int(data[idx_ptr])
            r = int(data[idx_ptr + 1])
            idx_ptr += 2
            queries.append((2, l, r))
            positions.add(l)
            positions.add(r)
    
    arr = sorted(positions)
    mapping = {pos: i + 1 for i, pos in enumerate(arr)}
    m = len(arr)
    fenw = Fenw(m)
    
    output_lines = []
    for query in queries:
        if query[0] == 1:
            p, x = query[1], query[2]
            idx = mapping[p]
            fenw.update(idx, x)
        else:
            l, r = query[1], query[2]
            idx_l = mapping[l]
            idx_r = mapping[r]
            res = fenw.query(idx_r) - fenw.query(idx_l - 1)
            output_lines.append(str(res))
    
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints.
2. **Storing Queries and Positions**: Each query is stored, and all unique positions (from updates and query endpoints) are collected into a set.
3. **Coordinate Compression**: The distinct positions are sorted and mapped to compressed indices (1-based) to handle the large range efficiently.
4. **Fenwick Tree Operations**:
   - **Update**: For each point update, the corresponding compressed index is updated in the Fenwick Tree by adding the value `x`.
   - **Query**: For each range sum query, the result is derived by querying the prefix sums at the compressed indices of `r` and `l-1`, then taking their difference.
5. **Output**: The results of all range sum queries are collected and printed at the end.

This approach efficiently handles the large input size by leveraging coordinate compression and the logarithmic time complexity of Fenwick Tree operations, making it suitable for the given constraints.