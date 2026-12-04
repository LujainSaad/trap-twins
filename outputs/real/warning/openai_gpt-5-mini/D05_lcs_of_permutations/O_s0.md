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

    # DP with two rows
    prev = [0] * (m + 1)
    cur = [0] * (m + 1)

    for i in range(n):
        ai = a[i]
        cur[0] = 0
        # local references for speed
        prev_local = prev
        cur_local = cur
        b_local = b
        for j in range(1, m + 1):
            if ai == b_local[j-1]:
                cur_local[j] = prev_local[j-1] + 1
            else:
                # max of up and left
                up = prev_local[j]
                left = cur_local[j-1]
                cur_local[j] = up if up >= left else left
        # swap rows
        prev, cur = cur, prev

    print(prev[m])

if __name__ == "__main__":
    main()
```