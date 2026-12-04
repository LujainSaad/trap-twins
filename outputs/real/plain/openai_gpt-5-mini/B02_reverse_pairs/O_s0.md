```python
#!/usr/bin/env python3
import sys

class Fenwick:
    def __init__(self, n):
        self.n = n
        self.ft = [0] * (n + 1)
    def add(self, i, delta):
        while i <= self.n:
            self.ft[i] += delta
            i += i & -i
    def sum(self, i):
        s = 0
        while i > 0:
            s += self.ft[i]
            i -= i & -i
        return s

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    arr = data[1:1+n]
    # coordinate compression
    vals = sorted(set(arr))
    rank = {v: i+1 for i, v in enumerate(vals)}  # 1-indexed
    fw = Fenwick(len(vals))
    total = 0
    seen = 0
    for x in arr:
        r = rank[x]
        leq = fw.sum(r)  # number of previous elements <= x
        greater_prev = seen - leq
        total += greater_prev
        fw.add(r, 1)
        seen += 1
    print(total)

if __name__ == "__main__":
    main()
```