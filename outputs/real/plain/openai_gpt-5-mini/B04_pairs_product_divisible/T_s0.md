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

    # count frequencies of gcd(ai, k)
    freq = {d:0 for d in divs}
    for val in a:
        g = gcd(val, k)
        # g is a divisor of k
        freq[g] = freq.get(g, 0) + 1

    # count pairs of divisors whose product is divisible by k
    m = len(divs)
    ans = 0
    for i in range(m):
        di = divs[i]
        fi = freq.get(di, 0)
        if fi == 0:
            continue
        for j in range(i, m):
            dj = divs[j]
            fj = freq.get(dj, 0)
            if fj == 0:
                continue
            if (di * dj) % k == 0:
                if i == j:
                    ans += fi * (fi - 1) // 2
                else:
                    ans += fi * fj
    print(ans)

if __name__ == "__main__":
    main()
```