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
    m = n // 2
    left = a[:m]
    right = a[m:]

    sums_left = []
    L = len(left)
    for mask in range(1 << L):
        s = 0
        # accumulate sum for this mask
        j = 0
        mm = mask
        while mm:
            if mm & 1:
                s += left[j]
            j += 1
            mm >>= 1
        sums_left.append(s)

    sums_right = []
    R = len(right)
    for mask in range(1 << R):
        s = 0
        j = 0
        mm = mask
        while mm:
            if mm & 1:
                s += right[j]
            j += 1
            mm >>= 1
        sums_right.append(s)

    cnt_right = Counter(sums_right)
    MOD = 10**9 + 7
    ans = 0
    for s in sums_left:
        need = S - s
        ans += cnt_right.get(need, 0)
    ans %= MOD
    print(ans)

if __name__ == "__main__":
    main()
```