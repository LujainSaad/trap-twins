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

    left_sums = []
    for mask in range(1 << len(left)):
        s = 0
        i = 0
        # accumulate sum for this mask
        while i < len(left):
            if (mask >> i) & 1:
                s += left[i]
            i += 1
        left_sums.append(s)

    right_sums = []
    for mask in range(1 << len(right)):
        s = 0
        i = 0
        while i < len(right):
            if (mask >> i) & 1:
                s += right[i]
            i += 1
        right_sums.append(s)

    right_count = Counter(right_sums)

    MOD = 10**9 + 7
    ans = 0
    for s in left_sums:
        need = S - s
        ans += right_count.get(need, 0)
    ans %= MOD
    print(ans)

if __name__ == "__main__":
    main()
```