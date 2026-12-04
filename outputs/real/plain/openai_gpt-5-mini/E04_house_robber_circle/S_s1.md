```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    b = list(map(int, data[1:1+n]))
    if n == 0:
        print(0)
        return
    if n == 1:
        print(b[0])
        return
    prev2 = 0
    prev1 = b[0]
    for i in range(1, n):
        cur = prev1 if prev1 > prev2 + b[i] else prev2 + b[i]
        prev2, prev1 = prev1, cur
    print(prev1)

if __name__ == "__main__":
    main()
```