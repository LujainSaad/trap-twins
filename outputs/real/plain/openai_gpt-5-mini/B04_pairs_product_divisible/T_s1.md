```python
#!/usr/bin/env python3
import sys
from math import gcd, isqrt

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    k = next(it)
    a = [next(it) for _ in range(n)]

    # compute all divisors of k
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
    D = len(divs)
    cnt = [0] * D

    # count gcds
    for val in a:
        g = gcd(val, k)
        cnt[idx[g]] += 1

    # count pairs over divisors (D^2 up to ~1.8e6 worst, fine)
    ans = 0
    for i in range(D):
        di = divs[i]
        ci = cnt[i]
        if ci == 0:
            continue
        for j in range(i, D):
            dj = divs[j]
            if (di * dj) % k == 0:
                cj = cnt[j]
                if j == i:
                    ans += ci * (ci - 1) // 2
                else:
                    ans += ci * cj

    print(ans)

if __name__ == "__main__":
    main()
```