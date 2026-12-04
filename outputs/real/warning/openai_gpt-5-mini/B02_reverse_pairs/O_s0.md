```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    # Coordinate compression
    vals = sorted(set(a))
    comp = {v: i+1 for i, v in enumerate(vals)}  # 1-indexed for BIT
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

    inv = 0
    # iterate from right to left, count numbers strictly less than current to the right
    for x in reversed(a):
        idx = comp[x]
        inv += bit_sum(idx - 1)
        bit_add(idx, 1)

    print(inv)

if __name__ == "__main__":
    main()
```