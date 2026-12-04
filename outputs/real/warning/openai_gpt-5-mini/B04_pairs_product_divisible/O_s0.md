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
    freq = {}
    for _ in range(n):
        a = int(next(it))
        r = a % k
        freq[r] = freq.get(r, 0) + 1

    ans = 0
    for r, cnt in list(freq.items()):
        c = (-r) % k  # complement such that (r + c) % k == 0
        if r == c:
            ans += cnt * (cnt - 1) // 2
        elif r < c:
            ans += cnt * freq.get(c, 0)
        # if r > c, that pair was/will be counted when processing c

    print(ans)

if __name__ == "__main__":
    main()
```