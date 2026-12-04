To solve this problem, we need to efficiently handle a large number of queries on an initially zero-filled array of size up to \(10^9\). The queries include point updates and range sum queries. Given the constraints, a naive approach using an actual array of size \(10^9\) is infeasible. Instead, we leverage coordinate compression and a Fenwick Tree (Binary Indexed Tree) to manage the sparse updates and queries efficiently.

### Approach
1. **Problem Analysis**: The array starts with all zeros. We need to process two types of queries:
   - **Update (1 p x)**: Add \(x\) to the element at position \(p\).
   - **Range Sum (2 l r)**: Compute the sum of elements from \(l\) to \(r\) inclusive.

2. **Key Insight**: Since \(n\) can be as large as \(10^9\) but the number of queries \(q\) is up to \(10^5\), the array is sparse. Only a small number of indices (at most \(3 \times 10^5\)) will be involved in updates or queries. We can use coordinate compression to map these indices to a smaller range.

3. **Coordinate Compression**: Collect all indices involved in any update or query. Sort these indices and map each to a compressed index (1-based) for efficient access.

4. **Fenwick Tree**: Use a Fenwick Tree to handle point updates and prefix sum queries efficiently. The tree is built on the compressed indices. For each range sum query, we determine the compressed indices corresponding to the original \(l\) and \(r\) values, then compute the sum as the difference of prefix sums.

5. **Handling Queries**:
   - **Update Query**: Convert position \(p\) to its compressed index and update the Fenwick Tree.
   - **Range Sum Query**: Convert \(l\) and \(r\) to compressed indices. If valid, compute the sum from \(l\) to \(r\) using prefix sums; otherwise, the sum is zero.

### Solution Code
```python
import sys
import bisect

class Fenw:
    def __init__(self, size):
        self.n = size
        self.tree = [0] * (self.n + 1)
    
    def update(self, index, delta):
        while index <= self.n:
            self.tree[index] += delta
            index += index & -index
            
    def prefix_query(self, index):
        s = 0
        while index:
            s += self.tree[index]
            index -= index & -index
        return s

def main():
    data = sys.stdin.read().splitlines()
    if not data:
        return
    
    n, q = map(int, data[0].split())
    queries = []
    points = set()
    
    index_line = 1
    for _ in range(q):
        parts = data[index_line].split()
        index_line += 1
        if parts[0] == '1':
            p = int(parts[1])
            x = int(parts[2])
            queries.append(('1', p, x))
            points.add(p)
        else:
            l = int(parts[1])
            r = int(parts[2])
            queries.append(('2', l, r))
            points.add(l)
            points.add(r)
            
    coords = sorted(points)
    m = len(coords)
    comp_map = {}
    for idx, val in enumerate(coords):
        comp_map[val] = idx + 1
        
    fenw = Fenw(m)
    output_lines = []
    
    for query in queries:
        if query[0] == '1':
            p, x = query[1], query[2]
            comp_index = comp_map[p]
            fenw.update(comp_index, x)
        else:
            l, r = query[1], query[2]
            low_idx = bisect.bisect_left(coords, l)
            high_idx = bisect.bisect_right(coords, r) - 1
            
            if low_idx <= high_idx:
                comp_low = low_idx + 1
                comp_high = high_idx + 1
                total = fenw.prefix_query(comp_high) - fenw.prefix_query(comp_low - 1)
            else:
                total = 0
            output_lines.append(str(total))
            
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints.
2. **Collecting Points**: All indices involved in updates or queries are stored in a set to avoid duplicates.
3. **Coordinate Compression**: The collected indices are sorted and mapped to compressed indices (1-based) for the Fenwick Tree.
4. **Processing Queries**:
   - **Update Queries**: The position \(p\) is converted to its compressed index, and the value \(x\) is added to the Fenwick Tree at that index.
   - **Range Sum Queries**: The range \([l, r]\) is converted to compressed indices. The sum is computed as the difference between the prefix sums at the compressed \(r\) and \(l-1\).
5. **Output**: Results for range sum queries are collected and printed at the end.

This approach efficiently handles the large array size by focusing only on the relevant indices and leveraging the Fenwick Tree for logarithmic time updates and queries.