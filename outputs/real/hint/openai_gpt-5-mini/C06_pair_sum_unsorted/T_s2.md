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
    arr = [int(next(it)) for _ in range(n)]
    from collections import Counter
    freq = Counter(arr)
    ans = 0
    for v, cnt in freq.items():
        c = K - v
        if v < c:
            ans += cnt * freq.get(c, 0)
        elif v == c:
            ans += cnt * (cnt - 1) // 2
        # if v > c we already counted when processing c
    print(ans)

if __name__ == "__main__":
    main()
```