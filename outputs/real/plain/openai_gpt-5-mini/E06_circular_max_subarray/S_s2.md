```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    arr = data[1:1+n]
    if not arr:
        print(0)
        return
    best = arr[0]
    cur = arr[0]
    for x in arr[1:]:
        cur = x if cur + x < x else cur + x
        if cur > best:
            best = cur
    print(best)

if __name__ == "__main__":
    main()
```