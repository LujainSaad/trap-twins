To solve this problem, we need to efficiently handle two types of queries on an initially zero-filled array of size `n`: updating a specific position with a given value and querying the sum of elements in a specified range. Given the constraints where `n` can be as large as \(10^9\) and the number of queries `q` can be up to \(10^5\), a direct approach using an array is infeasible due to memory limitations. Instead, we leverage coordinate compression and a Fenwick Tree (Binary Indexed Tree) to manage updates and range queries efficiently.

### Approach
1. **Coordinate Compression**: Since the array size is huge but the number of distinct indices involved in queries is limited (at most \(3 \times 10^5\)), we collect all indices mentioned in both update and query operations. These indices are then sorted and mapped to a compressed range (1 to number of distinct indices), allowing us to handle them in a manageable space.

2. **Fenwick Tree**: We use a Fenwick Tree to support efficient point updates and range sum queries. The tree is built over the compressed indices. Each update operation adds a value to a specific position in the compressed array, and each range query computes the sum of values between two compressed indices.

3. **Processing Queries**: For each query:
   - **Update Query ("1 p x")**: Map the position `p` to its compressed index and update the Fenwick Tree by adding `x` at this index.
   - **Range Query ("2 l r")**: Map the range `[l, r]` to the compressed indices. If no indices fall within the range, output 0. Otherwise, compute the sum of values in the compressed range using the Fenwick Tree's range query functionality.

### Solution Code
```python
import bisect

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

    def range_query(self, l, r):
        if l > r:
            return 0
        return self.query(r) - self.query(l - 1)

def main():
    import sys
    data = sys.stdin.read().splitlines()
    if not data:
        return
    
    n, q = map(int, data[0].split())
    queries = []
    indices_set = set()
    
    for i in range(1, q + 1):
        parts = data[i].split()
        if parts[0] == '1':
            p = int(parts[1])
            x = int(parts[2])
            queries.append(('1', p, x))
            indices_set.add(p)
        else:
            l_val = int(parts[1])
            r_val = int(parts[2])
            queries.append(('2', l_val, r_val))
            indices_set.add(l_val)
            indices_set.add(r_val)
    
    sorted_comp = sorted(indices_set)
    comp_map = {}
    for idx, val in enumerate(sorted_comp):
        comp_map[val] = idx + 1
    
    fenw = Fenw(len(sorted_comp))
    
    output_lines = []
    for qry in queries:
        if qry[0] == '1':
            p, x = qry[1], qry[2]
            comp_index = comp_map[p]
            fenw.update(comp_index, x)
        else:
            l, r = qry[1], qry[2]
            left_idx = bisect.bisect_left(sorted_comp, l)
            right_idx = bisect.bisect_right(sorted_comp, r) - 1
            if left_idx > right_idx:
                output_lines.append("0")
            else:
                comp_left = left_idx + 1
                comp_right = right_idx + 1
                res = fenw.range_query(comp_left, comp_right)
                output_lines.append(str(res))
    
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first line contains `n` (array size) and `q` (number of queries).
2. **Processing Queries**: Each subsequent line is processed to collect all indices involved in updates or queries. Update queries ("1 p x") add the position `p` to the set of indices, while range queries ("2 l r") add both `l` and `r`.
3. **Coordinate Compression**: The collected indices are sorted and mapped to a compressed range (1 to number of distinct indices). This allows us to handle large indices efficiently.
4. **Fenwick Tree Operations**: 
   - **Update**: For each update query, the corresponding compressed index is updated in the Fenwick Tree by adding the value `x`.
   - **Range Query**: For each range query, the compressed indices for `l` and `r` are found using binary search. The sum of values in this compressed range is computed using the Fenwick Tree's range query functionality.
5. **Output**: Results for range queries are collected and printed at the end to minimize I/O operations, enhancing performance.

This approach efficiently handles the large array size by focusing only on relevant indices and leveraging the Fenwick Tree for optimal update and query operations.