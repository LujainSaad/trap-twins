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

    # DP with two rows: dp_prev and dp_cur, size m+1
    dp_prev = [0] * (m + 1)
    for i in range(1, n + 1):
        ai = a[i-1]
        dp_cur = [0] * (m + 1)
        for j in range(1, m + 1):
            if ai == b[j-1]:
                dp_cur[j] = dp_prev[j-1] + 1
            else:
                # max of up (dp_prev[j]) and left (dp_cur[j-1])
                if dp_prev[j] >= dp_cur[j-1]:
                    dp_cur[j] = dp_prev[j]
                else:
                    dp_cur[j] = dp_cur[j-1]
        dp_prev = dp_cur
    print(dp_prev[m])

if __name__ == "__main__":
    main()
```