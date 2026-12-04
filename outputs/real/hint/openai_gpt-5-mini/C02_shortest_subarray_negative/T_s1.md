```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, K = data[0], data[1]
    a = data[2:2+n]
    # prefix sums
    P = [0] * (n + 1)
    for i in range(n):
        P[i+1] = P[i] + a[i]
    dq = deque()
    ans = n + 1
    for i in range(n + 1):
        # Maintain increasing prefix sums in deque
        while dq and P[i] <= P[dq[-1]]:
            dq.pop()
        # Check if current prefix - smallest prefix >= K
        while dq and P[i] - P[dq[0]] >= K:
            ans = min(ans, i - dq[0])
            dq.popleft()
        dq.append(i)
    if ans <= n:
        print(ans)
    else:
        print(-1)

if __name__ == "__main__":
    main()
```