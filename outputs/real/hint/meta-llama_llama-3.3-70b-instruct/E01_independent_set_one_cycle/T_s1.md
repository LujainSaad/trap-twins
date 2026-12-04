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

    # Find the cycle
    cycle = []
    visited = [False] * n
    stack = [0]
    parent = [-1] * n
    while stack:
        u = stack.pop()
        if visited[u]:
            continue
        visited[u] = True
        for v in graph[u]:
            if v == parent[u]:
                continue
            if visited[v]:
                # Found the cycle
                while u != v:
                    cycle.append(u)
                    u = parent[u]
                cycle.append(u)
                cycle.reverse()
                break
            else:
                parent[v] = u
                stack.append(v)

    # Remove the cycle
    for u in cycle:
        for v in graph[u]:
            if v not in cycle:
                graph[u].remove(v)

    # Find the maximum independent set in the tree
    dp = [0] * n
    stack = [u for u in range(n) if u not in cycle]
    while stack:
        u = stack.pop()
        dp[u] = w[u]
        for v in graph[u]:
            dp[u] = max(dp[u], dp[v] + w[u])
            graph[v].remove(u)
            stack.append(v)

    # Find the maximum independent set in the cycle
    cycle_dp = [0] * len(cycle)
    for i in range(len(cycle)):
        u = cycle[i]
        cycle_dp[i] = w[u]
        for j in range(i-1, -1, -1):
            if j == i-1:
                break
            v = cycle[j]
            cycle_dp[i] = max(cycle_dp[i], cycle_dp[j] + w[u])
    for i in range(len(cycle)-1, -1, -1):
        u = cycle[i]
        for j in range(i+1, len(cycle)):
            if j == (i+1) % len(cycle):
                break
            v = cycle[j]
            cycle_dp[i] = max(cycle_dp[i], cycle_dp[j] + w[u])

    # Combine the results
    ans = max(cycle_dp)
    for u in range(n):
        if u not in cycle:
            ans = max(ans, dp[u])
    print(ans)

if __name__ == "__main__":
    main()
```