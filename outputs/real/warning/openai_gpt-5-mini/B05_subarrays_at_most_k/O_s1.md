```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    K = int(next(it))
    ans = 0
    s = 0
    counts = {0: 1}
    for _ in range(n):
        a = int(next(it))
        s += a
        ans += counts.get(s - K, 0)
        counts[s] = counts.get(s, 0) + 1
    print(ans)

if __name__ == "__main__":
    main()
```