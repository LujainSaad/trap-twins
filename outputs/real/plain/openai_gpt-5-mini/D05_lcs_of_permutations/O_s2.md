```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it); m = next(it)
    a = [next(it) for _ in range(n)]
    b = [next(it) for _ in range(m)]

    # Use two-row DP to save memory: prev = dp for i-1, cur = dp for i
    prev = [0] * (m + 1)
    cur = [0] * (m + 1)

    for ai in a:
        # compute cur based on prev
        for j in range(1, m + 1):
            if ai == b[j-1]:
                cur[j] = prev[j-1] + 1
            else:
                # max(prev[j], cur[j-1])
                if prev[j] >= cur[j-1]:
                    cur[j] = prev[j]
                else:
                    cur[j] = cur[j-1]
        # swap rows
        prev, cur = cur, prev

    print(prev[m])

if __name__ == "__main__":
    main()
```