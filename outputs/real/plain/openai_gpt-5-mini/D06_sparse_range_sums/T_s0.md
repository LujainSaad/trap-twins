```python
#!/usr/bin/env python3
import sys
from bisect import bisect_left, bisect_right

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    it = iter(data)
    try:
        n = next(it)
    except StopIteration:
        return
    q = next(it)
    qs = []
    positions = []
    for _ in range(q):
        t = next(it)
        if t == 1:
            p = next(it); x = next(it)
            qs.append((1, p, x))
            positions.append(p)
        else:
            l = next(it); r = next(it)
            qs.append((2, l, r))
    pos = sorted(set(positions))
    m = len(pos)
    pos_to_idx = {pos[i]: i+1 for i in range(m)}
    # Fenwick tree 1-indexed
    if m > 0:
        bit = [0] * (m+1)
        def bit_add(i, val):
            while i <= m:
                bit[i] += val
                i += i & -i
        def bit_sum(i):
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s
    out_lines = []
    if m == 0:
        # no updates ever; all range sums are zero
        for typ, a, b in qs:
            if typ == 2:
                out_lines.append("0")
    else:
        for typ, a, b in qs:
            if typ == 1:
                idx = pos_to_idx[a]
                bit_add(idx, b)
            else:
                l = a; r = b
                idx_r = bisect_right(pos, r)
                idx_lminus = bisect_left(pos, l)
                sum_r = bit_sum(idx_r)
                sum_lminus = bit_sum(idx_lminus)
                out_lines.append(str(sum_r - sum_lminus))
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```