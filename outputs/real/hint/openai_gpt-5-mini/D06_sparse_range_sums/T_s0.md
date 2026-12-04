```python
#!/usr/bin/env python3
import sys
import bisect

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    q = int(next(it))
    queries = []
    pos_list = []
    for _ in range(q):
        t = next(it).decode()
        if t == '1':
            p = int(next(it)); x = int(next(it))
            queries.append((1, p, x))
            pos_list.append(p)
        else:
            # t == '2'
            l = int(next(it)); r = int(next(it))
            queries.append((2, l, r))
    # compress positions that are ever updated
    pos_unique = sorted(set(pos_list))
    m = len(pos_unique)
    if m == 0:
        # no updates at all; all range sums are zero
        out_lines = []
        for typ, a, b in queries:
            if typ == 2:
                out_lines.append("0")
        sys.stdout.write("\n".join(out_lines))
        return
    idx_map = {v:i+1 for i,v in enumerate(pos_unique)}  # 1-indexed for Fenwick

    class Fenwick:
        def __init__(self, n):
            self.n = n
            self.bit = [0] * (n+1)
        def add(self, i, delta):
            n = self.n
            bit = self.bit
            while i <= n:
                bit[i] += delta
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

    fw = Fenwick(m)
    out = []
    for qitem in queries:
        if qitem[0] == 1:
            _, p, x = qitem
            fw.add(idx_map[p], x)
        else:
            _, l, r = qitem
            li = bisect.bisect_left(pos_unique, l)
            ri = bisect.bisect_right(pos_unique, r) - 1
            if li > ri:
                out.append("0")
            else:
                res = fw.range_sum(li+1, ri+1)
                out.append(str(res))
    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    main()
```