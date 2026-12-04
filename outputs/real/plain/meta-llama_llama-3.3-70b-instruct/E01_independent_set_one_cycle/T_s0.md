```python
import sys

def read_ints():
    return map(int, sys.stdin.readline().split())

def read_int():
    return int(sys.stdin.readline())

def main():
    n = read_int()
    w = list(read_ints())
    graph = [[] for _ in range(n)]
    for _ in range(n):
        u, v = read_ints()
        graph[u-1].append(v-1)
        graph[v-1].append(u-1)

    max_weight = 0
    for i in range(n):
        max_weight = max(max_weight, w[i])

    dp = [[0, 0] for _ in range(n)]
    for i in range(n):
        dp[i][1] = w[i]

    for i in range(n):
        for j in graph[i]:
            dp[i][0] += max(dp[j][0], dp[j][1])

    max_population = max(dp[0][0], dp[0][1])
    for i in range(1, n):
        max_population = max(max_population, max(dp[i][0], dp[i][1]))

    print(max_population)

if __name__ == "__main__":
    main()
```