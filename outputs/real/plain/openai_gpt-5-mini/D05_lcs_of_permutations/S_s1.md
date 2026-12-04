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

    # ensure b is the shorter sequence to keep DP row small
    if len(b) > len(a):
        a, b = b, a
        n, m = m, n

    prev = [0] * (m + 1)
    curr = [0] * (m + 1)

    # Standard LCS DP with rolling array
    for i in range(1, n + 1):
        ai = a[i - 1]
        # j from 1..m
        for j in range(1, m + 1):
            if ai == b[j - 1]:
                curr[j] = prev[j - 1] + 1
            else:
                # max(prev[j], curr[j-1])
                if prev[j] >= curr[j - 1]:
                    curr[j] = prev[j]
                else:
                    curr[j] = curr[j - 1]
        prev, curr = curr, prev  # reuse lists

    print(prev[m])

if __name__ == "__main__":
    main()
```