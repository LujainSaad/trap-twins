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
    p_list = []
    for _ in range(q):
        t = int(next(it))
        if t == 1:
            p = int(next(it)); x = int(next(it))
            queries.append((1, p, x))
            p_list.append(p)
        else:
            l = int(next(it)); r = int(next(it))
            queries.append((2, l, r))

    pos = sorted(set(p_list))
    m = len(pos)
    if m > 0:
        idx_map = {v: i+1 for i, v in enumerate(pos)}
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
    else:
        # dummy functions when there are no updates ever
        idx_map = {}
        def bit_add(i, delta): pass
        def bit_sum(i): return 0

    out_lines = []
    for qry in queries:
        if qry[0] == 1:
            _, p, x = qry
            # p must be in idx_map if there was any type-1 overall
            if m > 0:
                bit_add(idx_map[p], x)
        else:
            _, l, r = qry
            if m == 0:
                out_lines.append("0")
            else:
                left = bisect.bisect_left(pos, l)
                right = bisect.bisect_right(pos, r) - 1
                if left > right:
                    out_lines.append("0")
                else:
                    res = bit_sum(right + 1) - bit_sum(left)
                    out_lines.append(str(res))

    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```