```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    max1 = -10**30
    max2 = -10**30
    min1 = 10**30
    min2 = 10**30
    for _ in range(n):
        x = int(next(it))
        # update max1, max2
        if x >= max1:
            max2 = max1
            max1 = x
        elif x > max2:
            max2 = x
        # update min1, min2
        if x <= min1:
            min2 = min1
            min1 = x
        elif x < min2:
            min2 = x
    prod1 = max1 * max2
    prod2 = min1 * min2
    res = prod1 if prod1 > prod2 else prod2
    print(res)

if __name__ == "__main__":
    main()
```