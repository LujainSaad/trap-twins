```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    K = int(next(it))
    a = [int(next(it)) for _ in range(n)]

    # Prefix sums
    P = [0] * (n + 1)
    for i in range(n):
        P[i+1] = P[i] + a[i]

    ans = n + 1
    dq = deque()  # stores indices of P in increasing order of P values

    for i in range(n+1):
        # If current prefix minus smallest prefix in deque >= K, update answer
        while dq and P[i] - P[dq[0]] >= K:
            ans = min(ans, i - dq.popleft())
        # Maintain deque monotonic: remove indices with prefix >= current prefix
        while dq and P[i] <= P[dq[-1]]:
            dq.pop()
        dq.append(i)

    if ans <= n:
        print(ans)
    else:
        print(-1)

if __name__ == "__main__":
    main()
```