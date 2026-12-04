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
    a = data[1:]
    if n == 0:
        print(0)
        return
    if n == 1:
        print(a[0])
        return
    # Exclude first (use houses 2..n) and exclude last (use houses 1..n-1)
    ans1 = rob_linear(a[1:])    # exclude first
    ans2 = rob_linear(a[:-1])   # exclude last
    print(ans1 if ans1 > ans2 else ans2)

if __name__ == "__main__":
    main()
```