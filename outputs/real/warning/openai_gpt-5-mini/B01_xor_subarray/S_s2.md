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
    best = arr[0]
    current = arr[0]
    for x in arr[1:]:
        current = x if current + x < x else current + x
        if current > best:
            best = current
    print(best)

if __name__ == "__main__":
    main()
```