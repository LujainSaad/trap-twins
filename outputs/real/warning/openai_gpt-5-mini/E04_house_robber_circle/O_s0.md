```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]
    if n == 0:
        print(0)
        return
    if n == 1:
        print(a[0])
        return
    prev2 = a[0]
    prev1 = max(a[0], a[1])
    for i in range(2, n):
        curr = max(prev1, prev2 + a[i])
        prev2, prev1 = prev1, curr
    print(prev1)

if __name__ == "__main__":
    main()
```