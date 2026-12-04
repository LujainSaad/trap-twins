Yes, this problem matches a well-known problem known as **Range Sum Query (RSQ) with point updates**. It's a classic problem in competitive programming and data structures.

### Key Differences from the Classic Version:
1. **Massive Array Size**  
   - Classic RSQ: Array size `n` is manageable (e.g., ≤ 10^6)  
   - This version: `n` can be up to **10^9**, making explicit array storage impossible.

2. **Sparse Updates/Queries**  
   - Classic RSQ: Typically processes all indices  
   - This version: Only a small subset of indices (≤ 3×10^5) are touched by queries, leveraging sparsity.

3. **Initial State**  
   - Classic RSQ: Often starts with a given non-zero array  
   - This version: Array starts as **all zeros**, and only updated positions change.

4. **Input Handling**  
   - Classic RSQ: Usually processes predefined array + queries  
   - This version: Queries are interleaved (update and sum requests mixed), requiring online processing.

### Solution Approach
The solution uses **coordinate compression** and a **Fenwick Tree (Binary Indexed Tree)**:
1. Collect all indices appearing in any query
2. Compress indices to a smaller range
3. Use Fenwick Tree for efficient point updates and range sums
4. Handle queries by mapping original indices to compressed positions

This approach efficiently handles the sparse operations and massive `n` constraint.

```python
import sys
import bisect

class Fenw:
    def __init__(self, size):
        self.n = size
        self.tree = [0] * (self.n + 1)
    
    def update(self, index, delta):
        i = index + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i
            
    def query_prefix(self, index):
        if index < 0:
            return 0
        i = index + 1
        s = 0
        while i:
            s += self.tree[i]
            i -= i & -i
        return s
    
    def query_range(self, l, r):
        if l > r:
            return 0
        return self.query_prefix(r) - self.query_prefix(l - 1)

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    q = int(data[1])
    queries = []
    index_set = set()
    ptr = 2
    
    for _ in range(q):
        t = data[ptr]; ptr += 1
        if t == '1':
            p = int(data[ptr]); ptr += 1
            x = int(data[ptr]); ptr += 1
            queries.append(('1', p, x))
            index_set.add(p)
        else:
            l = int(data[ptr]); ptr += 1
            r = int(data[ptr]); ptr += 1
            queries.append(('2', l, r))
            index_set.add(l)
            index_set.add(r)
            
    comp = sorted(index_set)
    m = len(comp)
    fenw = Fenw(m)
    
    output_lines = []
    for query in queries:
        if query[0] == '1':
            p, x = query[1], query[2]
            idx = bisect.bisect_left(comp, p)
            fenw.update(idx, x)
        else:
            l, r = query[1], query[2]
            low_idx = bisect.bisect_left(comp, l)
            high_idx = bisect.bisect_right(comp, r) - 1
            s = fenw.query_range(low_idx, high_idx) if low_idx <= high_idx else 0
            output_lines.append(str(s))
            
    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```