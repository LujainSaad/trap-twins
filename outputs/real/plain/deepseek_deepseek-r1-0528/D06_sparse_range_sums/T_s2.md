To solve this problem, we need to efficiently handle two types of queries on an initially zero-filled array of size `n`: updating a specific element and querying the sum of elements in a range. Given the constraints where `n` can be as large as \(10^9\) and the number of queries `q` can be up to \(10^5\), a direct approach using a traditional array is infeasible due to memory limitations. Instead, we use a sparse representation leveraging coordinate compression and a Fenwick Tree (Binary Indexed Tree) for efficient point updates and range sum queries.

### Approach
1. **Coordinate Compression**: Collect all distinct indices involved in any update or query operation. This includes:
   - Indices from update operations (`p`).
   - Indices from query operations (`l` and `r`).
   These indices are sorted and mapped to compressed indices (0-based) to reduce the problem size.

2. **Fenwick Tree (BIT)**: Construct a Fenwick Tree over the compressed indices. The Fenwick Tree supports:
   - **Point Update**: Add a value `x` to a specific compressed index.
   - **Range Query**: Compute the sum of values between two compressed indices (inclusive).

3. **Query Processing**:
   - For update queries (`1 p x`), map `p` to its compressed index and update the Fenwick Tree at that position by `x`.
   - For range queries (`2 l r`), map `l` and `r` to their respective compressed indices. Use binary search to find the smallest compressed index >= `l` and the largest compressed index <= `r`. The sum is then queried from the Fenwick Tree over this compressed range.

### Solution Code
```python
import bisect

class FenwTree:
    def __init__(self, size):
        self.n = size
        self.tree = [0] * (self.n + 1)
    
    def update(self, index, delta):
        while index <= self.n:
            self.tree[index] += delta
            index += index & -index
            
    def query_prefix(self, index):
        s = 0
        while index:
            s += self.tree[index]
            index -= index & -index
        return s
            
    def range_query(self, l, r):
        if l > r:
            return 0
        return self.query_prefix(r) - self.query_prefix(l - 1)

def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    q = int(data[1])
    queries = []
    points_set = set()
    index = 2
    for _ in range(q):
        t = data[index]
        index += 1
        if t == '1':
            p = int(data[index])
            x = int(data[index + 1])
            index += 2
            queries.append(('1', p, x))
            points_set.add(p)
        else:
            l = int(data[index])
            r = int(data[index + 1])
            index += 2
            queries.append(('2', l, r))
            points_set.add(l)
            points_set.add(r)
            
    points_list = sorted(points_set)
    mapping = {}
    for idx, pos in enumerate(points_list):
        mapping[pos] = idx
        
    m = len(points_list)
    fenw = FenwTree(m)
    
    output_lines = []
    for qry in queries:
        if qry[0] == '1':
            p, x = qry[1], qry[2]
            comp_idx = mapping[p]
            fenw.update(comp_idx + 1, x)
        else:
            l, r = qry[1], qry[2]
            left_idx = bisect.bisect_left(points_list, l)
            right_idx = bisect.bisect_right(points_list, r) - 1
            if left_idx > right_idx:
                output_lines.append("0")
            else:
                total = fenw.range_query(left_idx + 1, right_idx + 1)
                output_lines.append(str(total))
                
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first line contains `n` (array size) and `q` (number of queries).
2. **Processing Queries**: Each query is processed to collect relevant indices:
   - For update queries (`1 p x`), the index `p` is added to a set.
   - For range queries (`2 l r`), indices `l` and `r` are added to the set.
3. **Coordinate Compression**: The collected indices are sorted and mapped to compressed indices (0-based) to handle the sparse nature of the operations efficiently.
4. **Fenwick Tree Operations**:
   - **Update**: For each update query, the corresponding compressed index is updated in the Fenwick Tree by the value `x`.
   - **Range Query**: For each range query, the compressed indices for `l` and `r` are found using binary search. The sum over the compressed range is computed using the Fenwick Tree.
5. **Output**: Results for range queries are collected and printed at the end.

This approach efficiently handles the large array size by focusing only on the indices involved in operations, leveraging coordinate compression and the logarithmic time complexity of Fenwick Tree operations for updates and queries.