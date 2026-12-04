```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    # Kadane's algorithm
    cur = arr[0]
    best = arr[0]
    for x in arr[1:]:
        cur = x if cur < 0 and x > cur + x else cur + x if cur >= 0 else max(x, cur + x)
        # The above line ensures correct handling but can be simplified:
        # cur = max(x, cur + x)
        best = cur if cur > best else best
    print(best)

if __name__ == "__main__":
    main()
```