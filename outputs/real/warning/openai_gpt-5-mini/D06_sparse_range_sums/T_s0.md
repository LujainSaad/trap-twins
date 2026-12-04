```python
#!/usr/bin/env python3
import sys
import bisect

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)  # not actually used except for bounds
    q = next(it)
    queries = []
    upd_positions = []
    for _ in range(q):
        t = next(it)
        if t == 1:
            p = next(it)
            x = next(it)
            queries.append((1, p, x))
            upd_positions.append(p)
        else:
            l = next(it)
            r = next(it)
            queries.append((2, l, r))
    # compress update positions
    if upd_positions:
        pos_list = sorted(set(upd_positions))
        m = len(pos_list)
        pos_to_idx = {pos_list[i]: i+1 for i in range(m)}  # 1-indexed BIT
        # BIT implementation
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
                idx_r = bisect.bisect_right(pos_list, r)
                idx_lm1 = bisect.bisect_right(pos_list, l-1)
                res = bit_sum(idx_r) - bit_sum(idx_lm1)
                out_lines.append(str(res))
        sys.stdout.write("\n".join(out_lines))
    else:
        # No updates ever; all range sums are zero
        out_lines = []
        for qry in queries:
            if qry[0] == 2:
                out_lines.append("0")
        sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```