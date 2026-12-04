```python
import sys

MOD = 10**9 + 7

def read_input():
    h, w, k = map(int, sys.stdin.readline().split())
    shelves = set()
    for _ in range(k):
        ri, ci = map(int, sys.stdin.readline().split())
        shelves.add((ri-1, ci-1))
    return h, w, shelves

def calculate_routes(h, w, shelves):
    dp = [[0]*w for _ in range(h)]
    dp[0][0] = 1
    for i in range(h):
        for j in range(w):
            if (i, j) == (0, 0) or (i, j) in shelves:
                continue
            if i > 0:
                dp[i][j] += dp[i-1][j]
            if j > 0:
                dp[i][j] += dp[i][j-1]
            dp[i][j] %= MOD
    return dp[-1][-1]

def main():
    h, w, shelves = read_input()
    routes = calculate_routes(h, w, shelves)
    print(routes)

if __name__ == "__main__":
    main()
```