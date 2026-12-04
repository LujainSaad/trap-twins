```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n, K = data[0], data[1]
    a = data[2:2+n]

    # prefix sums
    P = [0] * (n + 1)
    for i in range(n):
        P[i+1] = P[i] + a[i]

    dq = deque()  # will store indices of P, with increasing P values
    ans = n + 1

    for j in range(n+1):
        # try to pop from left while we have a valid subarray ending at j-1 (prefix index j)
        while dq and P[j] - P[dq[0]] >= K:
            ans = min(ans, j - dq[0])
            dq.popleft()
        # maintain increasing order of prefix sums in deque
        while dq and P[j] <= P[dq[-1]]:
            dq.pop()
        dq.append(j)

    print(ans if ans <= n else -1)

if __name__ == "__main__":
    main()
```