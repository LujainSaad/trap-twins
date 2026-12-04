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
    idx = {d: i for i, d in enumerate(divs)}
    m = len(divs)

    # precompute for each divisor t the list of indices of divisors that are multiples of t
    multiples = {}
    for t in divs:
        lst = []
        for d in divs:
            if d % t == 0:
                lst.append(idx[d])
        multiples[t] = lst

    counts = [0] * m
    ans = 0
    for val in a:
        di = gcd(val, k)
        t = k // di
        # sum counts of previous gcds that are multiples of t
        for j in multiples[t]:
            ans += counts[j]
        counts[idx[di]] += 1

    print(ans)

if __name__ == "__main__":
    main()
```