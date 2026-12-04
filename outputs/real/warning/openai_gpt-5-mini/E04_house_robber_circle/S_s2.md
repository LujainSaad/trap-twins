```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    b = data[1:1+n]
    prev = 0  # max up to i-2
    cur = 0   # max up to i-1
    for x in b:
        tmp = cur if cur > prev + x else prev + x
        prev, cur = cur, tmp
    print(cur)

if __name__ == "__main__":
    main()
```