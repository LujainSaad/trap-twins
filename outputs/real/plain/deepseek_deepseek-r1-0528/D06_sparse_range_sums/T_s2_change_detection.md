This problem is a classic **Range Sum Query with Point Updates** problem, which is commonly solved using a Fenwick Tree (Binary Indexed Tree) or Segment Tree. However, the key difference here is the **extremely large array size** (up to \(10^9\)) compared to the **limited number of queries** (up to \(10^5\)). 

### Differences from the Well-Known Version:
1. **Array Size Constraints**:
   - **Classic Version**: The array size is manageable (e.g., \(10^5\) or \(10^6\)), allowing direct storage in memory.
   - **This Version**: The array size is up to \(10^9\), making it infeasible to store explicitly. Instead, we use **coordinate compression** to handle only the indices involved in queries.

2. **Sparse Updates and Queries**:
   - **Classic Version**: Typically processes contiguous ranges without compression.
   - **This Version**: Only indices from updates (`p`) and queries (`l`, `r`) are considered, leveraging **sparse representation** via coordinate compression.

3. **Handling Range Queries**:
   - **Classic Version**: Directly queries the entire array using Fenwick Tree indices.
   - **This Version**: Maps query ranges to compressed indices using binary search, ensuring efficient computation over sparse data.

### Solution Code
```python
import bisect
import sys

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
    data = sys.stdin.read().split()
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
    mapping = {pos: idx for idx, pos in enumerate(points_list)}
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
            left_pos = bisect.bisect_left(points_list, l)
            right_pos = bisect.bisect_right(points_list, r) - 1
            if left_pos > right_pos:
                output_lines.append("0")
            else:
                total = fenw.range_query(left_pos + 1, right_pos + 1)
                output_lines.append(str(total))
                
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints.
2. **Processing Queries**: Each query is parsed to collect relevant indices:
   - **Update Queries**: The index `p` is added to a set.
   - **Range Queries**: Indices `l` and `r` are added to the set.
3. **Coordinate Compression**: Unique indices are sorted and mapped to compressed indices (0-based) to handle sparsity.
4. **Fenwick Tree Operations**:
   - **Update**: For each update, the corresponding compressed index is updated in the Fenwick Tree by the value `x`.
   - **Range Query**: For each range query, compressed indices for `l` and `r` are found using binary search. The sum over the compressed range is computed using the Fenwick Tree.
5. **Output**: Results for range queries are collected and printed at the end.

This approach efficiently handles the large array size by focusing only on indices involved in operations, leveraging coordinate compression and the logarithmic time complexity of Fenwick Tree operations.