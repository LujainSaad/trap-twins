```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    b = [int(next(it)) for _ in range(m)]

    # Use classic O(n*m) DP with rolling array
    prev = [0] * (m + 1)
    for i in range(n):
        cur = [0] * (m + 1)
        ai = a[i]
        for j in range(1, m + 1):
            if ai == b[j-1]:
                cur[j] = prev[j-1] + 1
            else:
                # max of left (cur[j-1]) and up (prev[j])
                if prev[j] > cur[j-1]:
                    cur[j] = prev[j]
                else:
                    cur[j] = cur[j-1]
        prev = cur

    print(prev[m])

if __name__ == "__main__":
    main()
```