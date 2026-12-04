```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    vals = list(map(int, data[1:1+n]))
    # Find two largest values
    m1 = -1
    m2 = -1
    for x in vals:
        if x >= m1:
            m2 = m1
            m1 = x
        elif x > m2:
            m2 = x
    print(m1 * m2)

if __name__ == "__main__":
    main()
```