```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    k = next(it)
    ans = 0
    counts = {}
    for _ in range(n):
        a = next(it)
        r = a % k
        comp = (k - r) % k
        ans += counts.get(comp, 0)
        counts[r] = counts.get(r, 0) + 1
    print(ans)

if __name__ == "__main__":
    main()
```