```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)
    a = [next(it) for _ in range(n)]
    b = [next(it) for _ in range(m)]
    # DP with two rows: prev and cur
    prev = [0] * (m + 1)
    cur = [0] * (m + 1)
    for i in range(n):
        ai = a[i]
        # cur[0] is 0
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
    # result is in prev (since we swapped at the end of last iteration)
    print(prev[m])

if __name__ == "__main__":
    main()
```