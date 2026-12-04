```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, k = data[0], data[1]
    arr = data[2:2+n]

    counts = {}
    for a in arr:
        r = a % k
        counts[r] = counts.get(r, 0) + 1

    visited = set()
    ans = 0
    for r, cnt in counts.items():
        if r in visited:
            continue
        c = (-r) % k
        if c == r:
            ans += cnt * (cnt - 1) // 2
            visited.add(r)
        else:
            ans += cnt * counts.get(c, 0)
            visited.add(r)
            visited.add(c)

    print(ans)

if __name__ == "__main__":
    main()
```