```python
#!/usr/bin/env python3
import sys
from bisect import bisect_left, bisect_right

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    q = next(it)
    queries = []
    pos_list = []
    for _ in range(q):
        t = next(it)
        a = next(it)
        b = next(it)
        queries.append((t, a, b))
        if t == 1:
            pos_list.append(a)
    pos = sorted(set(pos_list))
    m = len(pos)
    # Fenwick tree (1-indexed)
    class Fenwick:
        def __init__(self, n):
            self.n = n
            self.bit = [0] * (n + 1)
        def add(self, i, v):
            # i: 1..n
            n = self.n
            bit = self.bit
            while i <= n:
                bit[i] += v
                i += i & -i
        def sum(self, i):
            s = 0
            bit = self.bit
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s
        def range_sum(self, l, r):
            if r < l:
                return 0
            return self.sum(r) - self.sum(l-1)
    out_lines = []
    if m == 0:
        # no updates ever; all range queries are zero
        for t, a, b in queries:
            if t == 2:
                out_lines.append("0")
    else:
        fw = Fenwick(m)
        for t, a, b in queries:
            if t == 1:
                p = a
                x = b
                idx = bisect_left(pos, p)
                # idx should be valid and pos[idx]==p
                # convert to 1-indexed
                fw.add(idx+1, x)
            else:
                l = a
                r = b
                li = bisect_left(pos, l)
                ri = bisect_right(pos, r) - 1
                if li > ri:
                    out_lines.append("0")
                else:
                    s = fw.range_sum(li+1, ri+1)
                    out_lines.append(str(s))
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```