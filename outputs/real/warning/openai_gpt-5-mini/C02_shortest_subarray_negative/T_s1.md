```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    K = int(next(it))
    a = [int(next(it)) for _ in range(n)]

    pref = [0] * (n + 1)
    for i in range(1, n + 1):
        pref[i] = pref[i-1] + a[i-1]

    dq = deque()  # will store indices of pref, increasing pref values
    ans = n + 1

    for i in range(n + 1):
        # try to shorten from left while condition holds
        while dq and pref[i] - pref[dq[0]] >= K:
            ans = min(ans, i - dq.popleft())
        # maintain increasing pref values in deque
        while dq and pref[i] <= pref[dq[-1]]:
            dq.pop()
        dq.append(i)

    if ans <= n:
        print(ans)
    else:
        print(-1)

if __name__ == "__main__":
    main()
```