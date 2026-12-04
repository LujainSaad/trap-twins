```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    s = list(map(int, data[1:1+n]))
    # Find the two largest values
    max1 = -1
    max2 = -1
    for x in s:
        if x >= max1:
            max2 = max1
            max1 = x
        elif x > max2:
            max2 = x
    print(max1 * max2)

if __name__ == "__main__":
    main()
```