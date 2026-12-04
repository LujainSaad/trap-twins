```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    k = data[1]
    arr = data[2:2+n]

    counts = {}
    ans = 0
    for a in arr:
        r = a % k
        comp = (k - r) % k
        ans += counts.get(comp, 0)
        counts[r] = counts.get(r, 0) + 1

    print(ans)

if __name__ == "__main__":
    main()
```