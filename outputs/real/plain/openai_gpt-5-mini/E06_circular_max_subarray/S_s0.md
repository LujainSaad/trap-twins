```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    # Kadane's algorithm (non-empty)
    cur = best = a[0]
    for x in a[1:]:
        cur = max(x, cur + x)
        if cur > best:
            best = cur
    print(best)

if __name__ == "__main__":
    main()
```