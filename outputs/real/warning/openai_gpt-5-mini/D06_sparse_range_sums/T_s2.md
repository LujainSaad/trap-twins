```python
#!/usr/bin/env python3
import sys
from bisect import bisect_right

def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    try:
        n = int(next(it))
    except StopIteration:
        return
    q = int(next(it))
    queries = []
    upd_positions = []
    for _ in range(q):
        t = next(it).decode()
        if t == '1':
            p = int(next(it)); x = int(next(it))
            queries.append((1, p, x))
            upd_positions.append(p)
        else:
            l = int(next(it)); r = int(next(it))
            queries.append((2, l, r))
    # coordinate compression of updated positions only
    if upd_positions:
        uniq = sorted(set(upd_positions))
        pos_to_idx = {p:i+1 for i,p in enumerate(uniq)}
        m = len(uniq)
        bit = [0]*(m+1)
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
        for qq in queries:
            if qq[0] == 1:
                _, p, x = qq
                idx = pos_to_idx[p]
                bit_add(idx, x)
            else:
                _, l, r = qq
                # sum of all updated positions <= r minus <= l-1
                ir = bisect_right(uniq, r)
                il = bisect_right(uniq, l-1)
                res = bit_sum(ir) - bit_sum(il)
                out_lines.append(str(res))
        sys.stdout.write("\n".join(out_lines))
    else:
        # no updates at all: all range sums are zero
        out_lines = []
        for qq in queries:
            if qq[0] == 2:
                out_lines.append("0")
        sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```