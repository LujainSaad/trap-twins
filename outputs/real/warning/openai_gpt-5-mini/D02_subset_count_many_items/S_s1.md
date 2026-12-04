```python
#!/usr/bin/env python3
import sys
from collections import Counter

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    S = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    n1 = n // 2
    n2 = n - n1
    a1 = a[:n1]
    a2 = a[n1:]
    sums1 = []
    sums2 = []
    for mask in range(1 << n1):
        s = 0
        m = mask
        i = 0
        while m:
            if m & 1:
                s += a1[i]
            i += 1
            m >>= 1
        sums1.append(s)
    for mask in range(1 << n2):
        s = 0
        m = mask
        i = 0
        while m:
            if m & 1:
                s += a2[i]
            i += 1
            m >>= 1
        sums2.append(s)
    c1 = Counter(sums1)
    c2 = Counter(sums2)
    MOD = 10**9 + 7
    ans = 0
    for s_val, cnt in c1.items():
        need = S - s_val
        if need in c2:
            ans = (ans + cnt * c2[need]) % MOD
    print(ans)

if __name__ == "__main__":
    main()
```