```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    arr = data[1:1+n]

    # Coordinate compression
    vals = sorted(set(arr))
    comp = {v:i+1 for i,v in enumerate(vals)}  # 1-based indices for Fenwick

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

    ans = 0
    seen = 0
    for x in arr:
        idx = comp[x]
        leq = bit_sum(idx)         # number of previous elements <= x
        greater = seen - leq       # number of previous elements > x
        ans += greater
        bit_add(idx, 1)
        seen += 1

    print(ans)

if __name__ == "__main__":
    main()
```