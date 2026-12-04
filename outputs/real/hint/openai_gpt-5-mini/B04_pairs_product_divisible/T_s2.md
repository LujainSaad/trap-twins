```python
#!/usr/bin/env python3
import sys
import math

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    k = next(it)
    freq = {}
    for _ in range(n):
        a = next(it)
        g = math.gcd(a, k)
        freq[g] = freq.get(g, 0) + 1

    ds = sorted(freq.keys())
    ans = 0
    m = len(ds)
    for i in range(m):
        d1 = ds[i]
        c1 = freq[d1]
        for j in range(i, m):
            d2 = ds[j]
            c2 = freq[d2]
            if (d1 * d2) % k == 0:
                if i == j:
                    ans += c1 * (c1 - 1) // 2
                else:
                    ans += c1 * c2
    print(ans)

if __name__ == "__main__":
    main()
```