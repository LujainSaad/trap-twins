```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]
    # Find the two largest values
    m1 = -1
    m2 = -1
    for x in a:
        if x >= m1:
            m2 = m1
            m1 = x
        elif x > m2:
            m2 = x
    print(m1 * m2)

if __name__ == "__main__":
    main()
```