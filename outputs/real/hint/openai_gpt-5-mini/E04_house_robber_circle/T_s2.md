```python
#!/usr/bin/env python3
import sys

def rob_linear(arr):
    prev, curr = 0, 0
    for x in arr:
        new_curr = curr if curr > prev + x else prev + x
        prev, curr = curr, new_curr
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
    # max of excluding first or excluding last
    ans = max(rob_linear(a[1:]), rob_linear(a[:-1]))
    print(ans)

if __name__ == "__main__":
    main()
```