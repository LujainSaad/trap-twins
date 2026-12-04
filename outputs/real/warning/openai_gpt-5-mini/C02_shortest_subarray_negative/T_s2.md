```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    K = next(it)
    a = [next(it) for _ in range(n)]
    # prefix sums
    P = [0] * (n + 1)
    for i in range(n):
        P[i+1] = P[i] + a[i]
    dq = deque()  # will store indices of P in increasing order of P value
    ans = n + 1
    for i in range(n+1):
        # try to shrink from left while condition satisfied
        while dq and P[i] - P[dq[0]] >= K:
            ans = min(ans, i - dq[0])
            dq.popleft()
        # maintain increasing order of prefix sums in deque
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