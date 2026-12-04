```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    S = int(next(it))
    a = [int(next(it)) for _ in range(n)]

    MOD = 10**9 + 7

    m = n // 2
    left = a[:m]
    right = a[m:]

    from collections import Counter
    cntL = Counter()
    for mask in range(1 << m):
        s = 0
        # sum bits
        i = 0
        mm = mask
        while mm:
            lb = (mm & -mm)
            j = (lb.bit_length() - 1)
            s += left[j]
            mm &= mm - 1
        cntL[s] += 1

    cntR = Counter()
    rlen = n - m
    for mask in range(1 << rlen):
        s = 0
        mm = mask
        while mm:
            lb = (mm & -mm)
            j = (lb.bit_length() - 1)
            s += right[j]
            mm &= mm - 1
        cntR[s] += 1

    ans = 0
    for sL, cL in cntL.items():
        need = S - sL
        cR = cntR.get(need, 0)
        if cR:
            ans = (ans + cL * cR) % MOD

    print(ans)

if __name__ == "__main__":
    main()
```