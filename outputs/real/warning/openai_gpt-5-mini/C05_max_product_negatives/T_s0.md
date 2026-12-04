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
    arr.sort()
    # candidates: product of two smallest, and product of two largest
    prod1 = arr[0] * arr[1]
    prod2 = arr[-1] * arr[-2]
    print(max(prod1, prod2))

if __name__ == "__main__":
    main()
```