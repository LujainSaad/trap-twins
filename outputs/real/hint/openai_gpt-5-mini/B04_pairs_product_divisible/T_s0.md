```python
#!/usr/bin/env python3
import sys
from math import gcd, isqrt

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    k = int(next(it))
    a = [int(next(it)) for _ in range(n)]

    # compute divisors of k
    divs = []
    r = isqrt(k)
    for i in range(1, r+1):
        if k % i == 0:
            divs.append(i)
            j = k // i
            if j != i:
                divs.append(j)
    divs.sort()
    idx = {d:i for i,d in enumerate(divs)}
    m = len(divs)

    # precompute for each divisor t the list of divisors that are multiples of t
    mults = [[] for _ in range(m)]
    for i, d in enumerate(divs):
        for j, e in enumerate(divs):
            if e % d == 0:
                mults[i].append(j)

    counts = [0]*m
    ans = 0
    for val in a:
        g = gcd(val, k)
        # t = k // g is a divisor of k; need all previous gcds that are multiples of t
        t = k // g
        ti = idx[t]
        # sum counts for divisors that are multiples of t
        s = 0
        for j in mults[ti]:
            s += counts[j]
        ans += s
        counts[idx[g]] += 1

    print(ans)

if __name__ == "__main__":
    main()
```