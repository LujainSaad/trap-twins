```python
#!/usr/bin/env python3
import sys

def rob_linear(arr):
    prev = 0  # max up to previous-1
    curr = 0  # max up to previous
    for x in arr:
        prev, curr = curr, max(curr, prev + x)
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
    # Two cases: exclude first, or exclude last
    res1 = rob_linear(a[:-1])  # consider houses 1..n-1 (0-based)
    res2 = rob_linear(a[1:])   # consider houses 2..n (0-based)
    print(max(res1, res2))

if __name__ == "__main__":
    main()
```