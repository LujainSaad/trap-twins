```python
#!/usr/bin/env python3
import sys
from math import gcd

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    k = next(it)
    arr = [next(it) for _ in range(n)]
    freq = {}
    for a in arr:
        g = gcd(a, k)
        freq[g] = freq.get(g, 0) + 1

    keys = list(freq.keys())
    m = len(keys)
    ans = 0
    # iterate pairs of gcd-values (keys)
    for i in range(m):
        gi = keys[i]
        ci = freq[gi]
        # j from i..m-1
        for j in range(i, m):
            gj = keys[j]
            cj = freq[gj]
            if (gi * gj) % k == 0:
                if i == j:
                    ans += ci * (ci - 1) // 2
                else:
                    ans += ci * cj
    print(ans)

if __name__ == "__main__":
    main()
```