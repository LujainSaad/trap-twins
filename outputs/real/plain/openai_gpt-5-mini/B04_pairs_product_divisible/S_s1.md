```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    k = int(next(it))
    counts = {}
    for _ in range(n):
        a = int(next(it))
        r = a % k
        counts[r] = counts.get(r, 0) + 1

    seen = set()
    ans = 0
    for r, c in list(counts.items()):
        if r in seen:
            continue
        s = (-r) % k
        if s == r:
            ans += c * (c - 1) // 2
            seen.add(r)
        else:
            cs = counts.get(s, 0)
            ans += c * cs
            seen.add(r)
            seen.add(s)
    print(ans)

if __name__ == "__main__":
    main()
```