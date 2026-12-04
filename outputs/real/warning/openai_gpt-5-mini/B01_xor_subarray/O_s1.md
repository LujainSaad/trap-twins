```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    arr = data[1:1+n]
    # Kadane's algorithm
    cur = arr[0]
    best = arr[0]
    for x in arr[1:]:
        cur = x if cur < 0 and x > cur + x else cur + x if cur >= 0 else x if x > cur + x else cur + x
        # The above is a compact way but simpler is:
        # cur = max(x, cur + x)
        # For clarity, replace with straightforward:
    # Recompute using straightforward loop to avoid confusion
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