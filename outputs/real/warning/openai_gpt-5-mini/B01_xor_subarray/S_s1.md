```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]
    cur = best = arr[0]
    for x in arr[1:]:
        cur = x if x > cur + x else cur + x
        if cur > best:
            best = cur
    print(best)

if __name__ == "__main__":
    main()
```