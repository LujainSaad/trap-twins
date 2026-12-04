```python
#!/usr/bin/env python3
import sys
from bisect import bisect_left, bisect_right

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)  # not really used because n can be large but sparse updates
    q = next(it)
    queries = []
    coords = []
    for _ in range(q):
        t = next(it)
        if t == 1:
            p = next(it); x = next(it)
            queries.append((1, p, x))
            coords.append(p)
        else:
            l = next(it); r = next(it)
            queries.append((2, l, r))
    # Coordinate compress update positions
    coords_sorted = sorted(set(coords))
    pos_to_idx = {v: i+1 for i, v in enumerate(coords_sorted)}  # 1-based for BIT
    m = len(coords_sorted)
    # Fenwick / BIT
    bit = [0] * (m + 1)
    def bit_add(i, delta):
        while i <= m:
            bit[i] += delta
            i += i & -i
    def bit_sum(i):
        s = 0
        while i > 0:
            s += bit[i]
            i -= i & -i
        return s

    out_lines = []
    for qry in queries:
        if qry[0] == 1:
            _, p, x = qry
            idx = pos_to_idx[p]
            bit_add(idx, x)
        else:
            _, l, r = qry
            if m == 0:
                out_lines.append("0")
                continue
            left = bisect_left(coords_sorted, l)      # 0-based
            right = bisect_right(coords_sorted, r) - 1
            if left <= right:
                res = bit_sum(right + 1) - bit_sum(left)
                out_lines.append(str(res))
            else:
                out_lines.append("0")
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```