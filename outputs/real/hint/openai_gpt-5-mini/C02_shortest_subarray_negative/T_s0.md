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

    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i+1] = prefix[i] + a[i]

    dq = deque()  # will store indices of prefix, with increasing prefix values
    ans = n + 1

    for i in range(n + 1):
        # Try to shorten from the left while we have a valid subarray
        while dq and prefix[i] - prefix[dq[0]] >= K:
            ans = min(ans, i - dq.popleft())
        # Maintain increasing prefix sums in deque
        while dq and prefix[i] <= prefix[dq[-1]]:
            dq.pop()
        dq.append(i)

    if ans <= n:
        print(ans)
    else:
        print(-1)

if __name__ == "__main__":
    main()
```