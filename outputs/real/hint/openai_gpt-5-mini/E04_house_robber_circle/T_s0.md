```python
#!/usr/bin/env python3
import sys

def rob_linear(arr):
    prev = 0
    curr = 0
    for x in arr:
        new_curr = curr if curr > prev + x else prev + x
        prev, curr = curr, new_curr
    return curr

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    a = data[1:]
    if n == 0:
        print(0)
        return
    if n == 1:
        print(a[0])
        return
    # exclude last or exclude first
    ans = max(rob_linear(a[:-1]), rob_linear(a[1:]))
    print(ans)

if __name__ == "__main__":
    main()
```