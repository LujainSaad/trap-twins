```python
#!/usr/bin/env python3
import sys
import bisect

def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    try:
        n = int(next(it))
    except StopIteration:
        return
    q = int(next(it))
    queries = []
    positions = []
    for _ in range(q):
        t = next(it)
        if t == b'1':
            p = int(next(it)); x = int(next(it))
            queries.append((1, p, x))
            positions.append(p)
        else:
            # t == b'2'
            l = int(next(it)); r = int(next(it))
            queries.append((2, l, r))
    # coordinate compress positions (unique)
    positions = sorted(set(positions))
    m = len(positions)
    pos_to_idx = {pos: i+1 for i, pos in enumerate(positions)}  # 1-based

    # Fenwick tree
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
    if m == 0:
        # no updates ever; all range sums are 0
        for qry in queries:
            if qry[0] == 2:
                out_lines.append("0")
    else:
        for qry in queries:
            if qry[0] == 1:
                _, p, x = qry
                idx = pos_to_idx[p]
                bit_add(idx, x)
            else:
                _, l, r = qry
                lo = bisect.bisect_left(positions, l)
                if lo == m:
                    out_lines.append("0")
                    continue
                hi = bisect.bisect_right(positions, r) - 1
                if hi < lo:
                    out_lines.append("0")
                    continue
                s = bit_sum(hi+1) - bit_sum(lo)
                out_lines.append(str(s))
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```