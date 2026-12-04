```python
#!/usr/bin/env python3
import sys
from math import gcd
from collections import Counter

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    k = int(next(it))
    cnt = Counter()
    for _ in range(n):
        a = int(next(it))
        g = gcd(a, k)
        cnt[g] += 1

    keys = list(cnt.keys())
    keys.sort()
    ans = 0
    m = len(keys)
    for i in range(m):
        x = keys[i]
        cx = cnt[x]
        # pairs with itself
        if (x * x) % k == 0:
            ans += cx * (cx - 1) // 2
        # pairs with larger keys
        for j in range(i+1, m):
            y = keys[j]
            if (x * y) % k == 0:
                ans += cx * cnt[y]
    print(ans)

if __name__ == "__main__":
    main()
```