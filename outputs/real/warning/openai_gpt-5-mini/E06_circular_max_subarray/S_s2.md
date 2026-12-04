```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    # Kadane's algorithm for maximum subarray sum (non-empty)
    cur = arr[0]
    best = arr[0]
    for x in arr[1:]:
        if cur + x < x:
            cur = x
        else:
            cur = cur + x
        if cur > best:
            best = cur
    print(best)

if __name__ == "__main__":
    main()
```