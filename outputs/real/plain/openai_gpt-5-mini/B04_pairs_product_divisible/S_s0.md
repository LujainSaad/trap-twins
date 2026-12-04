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
    arr = [int(next(it)) for _ in range(n)]
    rems = Counter((a % k) for a in arr)
    ans = 0
    seen = set()
    for r, f in rems.items():
        if r in seen:
            continue
        comp = (-r) % k
        if r == comp:
            ans += f * (f - 1) // 2
            seen.add(r)
        else:
            ans += f * rems.get(comp, 0)
            seen.add(r)
            seen.add(comp)
    print(ans)

if __name__ == "__main__":
    main()
```