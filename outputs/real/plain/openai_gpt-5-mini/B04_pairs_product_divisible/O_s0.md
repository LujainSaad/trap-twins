```python
#!/usr/bin/env python3
import sys
from collections import defaultdict

def main():
    data = list(map(int, sys.stdin.read().split()))
    if not data:
        return
    n, k = data[0], data[1]
    a = data[2:2+n]
    counts = defaultdict(int)
    ans = 0
    for x in a:
        r = x % k
        comp = (-r) % k
        ans += counts.get(comp, 0)
        counts[r] += 1
    print(ans)

if __name__ == "__main__":
    main()
```