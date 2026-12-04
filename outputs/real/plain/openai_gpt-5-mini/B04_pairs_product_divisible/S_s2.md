```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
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
    for r, c in counts.items():
        if r in seen:
            continue
        comp = (-r) % k  # (k - r) % k
        if comp == r:
            ans += c * (c - 1) // 2
            seen.add(r)
        else:
            c2 = counts.get(comp, 0)
            ans += c * c2
            seen.add(r)
            seen.add(comp)
    print(ans)

if __name__ == "__main__":
    main()
```