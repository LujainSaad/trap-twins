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

    # Use two-row DP for LCS
    prev = [0] * (m + 1)
    for ai in a:
        cur = [0] * (m + 1)
        # j from 1..m, b index j-1
        for j in range(1, m + 1):
            if ai == b[j - 1]:
                cur[j] = prev[j - 1] + 1
            else:
                # max of coming from top (prev[j]) or left (cur[j-1])
                if prev[j] >= cur[j - 1]:
                    cur[j] = prev[j]
                else:
                    cur[j] = cur[j - 1]
        prev = cur
    print(prev[m])

if __name__ == "__main__":
    main()
```