```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    try:
        n = int(next(it))
        K = int(next(it))
    except StopIteration:
        return
    a = []
    for _ in range(n):
        try:
            a.append(int(next(it)))
        except StopIteration:
            a.append(0)
    left = 0
    cur = 0
    ans = n + 1
    for right in range(n):
        cur += a[right]
        while cur >= K:
            ans = min(ans, right - left + 1)
            cur -= a[left]
            left += 1
    if ans == n + 1:
        print(-1)
    else:
        print(ans)

if __name__ == "__main__":
    main()
```