```python
#!/usr/bin/env python3
import sys

def rob_linear(arr):
    prev = 0
    curr = 0
    for x in arr:
        prev, curr = curr, max(curr, prev + x)
    return curr

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    if n == 1:
        print(a[0])
        return
    # Two cases: exclude first, or exclude last
    ans1 = rob_linear(a[1:])   # exclude first
    ans2 = rob_linear(a[:-1])  # exclude last
    print(max(ans1, ans2))

if __name__ == "__main__":
    main()
```