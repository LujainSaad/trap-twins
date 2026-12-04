```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    try:
        n = int(next(it))
    except StopIteration:
        return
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
    # coordinate compress positions from type1
    if pos_list:
        uniq = sorted(set(pos_list))
        idx = {v:i+1 for i,v in enumerate(uniq)}  # 1-indexed for Fenwick
        m = len(uniq)
        # Fenwick tree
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
        import bisect
        for qu in queries:
            if qu[0] == 1:
                _, p, x = qu
                bit_add(idx[p], x)
            else:
                _, l, r = qu
                # find leftmost index >= l, rightmost index <= r
                li = bisect.bisect_left(uniq, l) + 1
                ri = bisect.bisect_right(uniq, r)
                if li > ri:
                    out_lines.append("0")
                else:
                    s = bit_sum(ri) - bit_sum(li-1)
                    out_lines.append(str(s))
    else:
        # no updates at all; all sums are zero
        out_lines = []
        for qu in queries:
            if qu[0] == 2:
                out_lines.append("0")
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```