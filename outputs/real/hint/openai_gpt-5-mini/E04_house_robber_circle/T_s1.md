```python
#!/usr/bin/env python3
import sys

def rob_linear(nums):
    prev = 0
    curr = 0
    for x in nums:
        new = curr if curr > prev + x else prev + x
        prev, curr = curr, new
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
    # Exclude last or exclude first
    ans1 = rob_linear(a[:-1])
    ans2 = rob_linear(a[1:])
    print(max(ans1, ans2))

if __name__ == "__main__":
    main()
```