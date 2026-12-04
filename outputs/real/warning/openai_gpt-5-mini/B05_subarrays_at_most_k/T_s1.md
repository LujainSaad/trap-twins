```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    K = next(it)
    a = [next(it) for _ in range(n)]
    res = 0
    cur = 0
    r = 0
    for l in range(n):
        while r < n and cur + a[r] <= K:
            cur += a[r]
            r += 1
        # All subarrays starting at l and ending before r are valid: count = r - l
        res += (r - l)
        # Move left pointer
        if r == l:
            # Window empty, move both pointers
            r += 1
        else:
            cur -= a[l]
    print(res)

if __name__ == "__main__":
    main()
```