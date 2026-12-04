```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]
    # find the two largest values
    first = -1
    second = -1
    for x in a:
        if x >= first:
            second = first
            first = x
        elif x > second:
            second = x
    print(first * second)

if __name__ == "__main__":
    main()
```