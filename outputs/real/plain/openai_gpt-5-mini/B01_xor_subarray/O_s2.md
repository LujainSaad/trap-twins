```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    arr = data[1:1+n]
    # Kadane's algorithm
    cur = arr[0]
    best = arr[0]
    for x in arr[1:]:
        cur = max(x, cur + x)
        if cur > best:
            best = cur
    print(best)

if __name__ == "__main__":
    main()
```