```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]
    # find two largest and two smallest
    max1 = max2 = -10**30
    min1 = min2 = 10**30
    for x in a:
        if x >= max1:
            max2 = max1
            max1 = x
        elif x > max2:
            max2 = x
        if x <= min1:
            min2 = min1
            min1 = x
        elif x < min2:
            min2 = x
    prod1 = max1 * max2
    prod2 = min1 * min2
    print(prod1 if prod1 > prod2 else prod2)

if __name__ == "__main__":
    main()
```