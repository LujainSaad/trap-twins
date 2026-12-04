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
    k = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    counts = Counter(x % k for x in a)
    ans = 0
    half = None
    if k % 2 == 0:
        half = k // 2
    for r, cnt in counts.items():
        if r == 0:
            ans += cnt * (cnt - 1) // 2
        elif half is not None and r == half:
            ans += cnt * (cnt - 1) // 2
        else:
            partner = (k - r) % k
            if partner in counts and r < partner:
                ans += cnt * counts[partner]
    print(ans)

if __name__ == "__main__":
    main()
```