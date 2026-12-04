```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    b = data[1:1+n]
    if n == 0:
        print(0)
        return
    if n == 1:
        print(b[0] if b else 0)
        return
    prev2 = 0
    prev1 = b[0]
    for x in b[1:]:
        cur = prev1 if prev1 >= prev2 + x else prev2 + x
        prev2, prev1 = prev1, cur
    print(prev1)

if __name__ == "__main__":
    main()
```