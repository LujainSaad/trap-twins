```python
#!/usr/bin/env python3
import sys

def rob_linear(nums):
    prev = 0
    curr = 0
    for x in nums:
        prev, curr = curr, max(curr, prev + x)
    return curr

def main():
    data = sys.stdin.buffer.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    if n == 1:
        print(a[0])
        return
    # Exclude first or exclude last
    res1 = rob_linear(a[1:])    # take from 2..n
    res2 = rob_linear(a[:-1])   # take from 1..n-1
    print(max(res1, res2))

if __name__ == "__main__":
    main()
```