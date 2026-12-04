```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]
    best = -10**30
    cur = 0
    for x in arr:
        if cur + x < x:
            cur = x
        else:
            cur += x
        if cur > best:
            best = cur
    print(best)

if __name__ == "__main__":
    main()
```