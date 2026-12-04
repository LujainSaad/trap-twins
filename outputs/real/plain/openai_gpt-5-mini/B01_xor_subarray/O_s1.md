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
    current = arr[0]
    best = arr[0]
    for x in arr[1:]:
        if current + x < x:
            current = x
        else:
            current = current + x
        if current > best:
            best = current
    print(best)

if __name__ == "__main__":
    main()
```