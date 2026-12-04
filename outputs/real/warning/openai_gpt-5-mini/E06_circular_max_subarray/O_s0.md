```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    # Kadane's algorithm
    best = a[0]
    cur = a[0]
    for x in a[1:]:
        cur = x if cur < 0 and x > cur + x else cur + x  # alternative but simpler below
        # The above line is a bit tricky; safer to use:
    # Recompute properly to avoid subtlety
    best = a[0]
    cur = a[0]
    for x in a[1:]:
        if cur < 0:
            cur = x
        else:
            cur = cur + x
        if cur > best:
            best = cur
    print(best)

if __name__ == "__main__":
    main()
```