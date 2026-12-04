```python
#!/usr/bin/env python3
import sys

def rob_linear(arr):
    prev = 0
    curr = 0
    for x in arr:
        new = curr if curr > prev + x else prev + x
        prev, curr = curr, new
    return curr

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]
    if n == 1:
        print(a[0])
        return
    ans = max(rob_linear(a[:-1]), rob_linear(a[1:]))
    print(ans)

if __name__ == "__main__":
    main()
```