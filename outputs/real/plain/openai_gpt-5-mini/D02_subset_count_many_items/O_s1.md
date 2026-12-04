```python
#!/usr/bin/env python3
import sys
from collections import Counter

def main():
    data = sys.stdin.buffer.read().split()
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

    sums_left = []
    # enumerate subset sums for left
    L = len(left)
    for mask in range(1 << L):
        s = 0
        j = 0
        mm = mask
        while mm:
            if mm & 1:
                s += left[j]
            j += 1
            mm >>= 1
        sums_left.append(s)

    # enumerate subset sums for right and count
    R = len(right)
    counter_right = Counter()
    for mask in range(1 << R):
        s = 0
        j = 0
        mm = mask
        while mm:
            if mm & 1:
                s += right[j]
            j += 1
            mm >>= 1
        counter_right[s] += 1

    total = 0
    for s in sums_left:
        need = S - s
        total += counter_right.get(need, 0)
    total %= MOD
    print(total)

if __name__ == "__main__":
    main()
```