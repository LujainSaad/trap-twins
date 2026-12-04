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
    comp = {v:i+1 for i,v in enumerate(vals)}  # 1-indexed ranks

    m = len(vals)
    bit = [0] * (m+1)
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

    inv = 0
    seen = 0
    for x in a:
        r = comp[x]
        # number of previous elements greater than x = seen - count <= x
        leq = bit_sum(r)
        inv += seen - leq
        bit_add(r, 1)
        seen += 1

    print(inv)

if __name__ == "__main__":
    main()
```