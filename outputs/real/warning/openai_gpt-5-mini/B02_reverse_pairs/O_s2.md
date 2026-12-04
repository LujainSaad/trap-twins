```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]

    # Coordinate compression
    vals = sorted(set(a))
    comp = {v:i+1 for i,v in enumerate(vals)}  # ranks 1..m
    m = len(vals)

    # Fenwick tree (BIT) for frequencies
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

    ans = 0
    total = 0
    for x in a:
        r = comp[x]
        # number of previous elements strictly greater than x:
        greater = total - bit_sum(r)
        ans += greater
        bit_add(r, 1)
        total += 1

    sys.stdout.write(str(ans))

if __name__ == "__main__":
    main()
```