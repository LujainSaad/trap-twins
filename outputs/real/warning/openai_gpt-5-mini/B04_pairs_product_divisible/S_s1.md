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
    a = [next(it) for _ in range(n)]
    counts = {}
    for val in a:
        r = val % k
        counts[r] = counts.get(r, 0) + 1

    ans = 0
    visited = set()
    for r, cnt in list(counts.items()):
        if r in visited:
            continue
        c = (-r) % k
        if c not in counts:
            # no complement present; mark r visited and continue
            visited.add(r)
            continue
        if r == c:
            ans += cnt * (cnt - 1) // 2
            visited.add(r)
        else:
            ans += cnt * counts[c]
            visited.add(r)
            visited.add(c)

    print(ans)

if __name__ == "__main__":
    main()
```