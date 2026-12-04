```python
import sys

def read_ints():
    return map(int, sys.stdin.readline().split())

def read_int():
    return int(sys.stdin.readline())

def main():
    n = read_int()
    requests = []
    for _ in range(n):
        si, ei, vi = read_ints()
        requests.append((si, ei, vi))

    requests.sort(key=lambda x: x[1])

    dp = [0] * n
    dp[0] = requests[0][2]

    for i in range(1, n):
        max_val = requests[i][2]
        for j in range(i):
            if requests[j][1] <= requests[i][0]:
                max_val = max(max_val, dp[j] + requests[i][2])
        dp[i] = max(max_val, dp[i-1])

    print(dp[-1])

if __name__ == "__main__":
    main()
```