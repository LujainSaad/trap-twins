```python
#!/usr/bin/env python3
import sys
from math import gcd

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    k = next(it)
    a = [next(it) for _ in range(n)]
    freq = {}
    for val in a:
        g = gcd(val, k)
        freq[g] = freq.get(g, 0) + 1

    keys = list(freq.keys())
    ans = 0
    m = len(keys)
    for i in range(m):
        d1 = keys[i]
        c1 = freq[d1]
        # pairs with itself
        if (d1 * d1) % k == 0:
            ans += c1 * (c1 - 1) // 2
        # pairs with larger keys
        for j in range(i+1, m):
            d2 = keys[j]
            if (d1 * d2) % k == 0:
                ans += c1 * freq[d2]
    print(ans)

if __name__ == "__main__":
    main()
```