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

    # Remove the cycle edges
    for u in cycle:
        for v in graph[u]:
            if v in cycle:
                graph[u].remove(v)

    # Find the maximum independent set
    dp = [0] * n
    for u in range(n):
        if not graph[u]:
            dp[u] = w[u]
        else:
            for v in graph[u]:
                dp[u] = max(dp[u], dp[v])
            dp[u] = max(dp[u], w[u])

    # Add the maximum population of the cycle
    max_cycle_population = 0
    for i in range(len(cycle)):
        if i % 2 == 0:
            max_cycle_population = max(max_cycle_population, w[cycle[i]])
    print(max_cycle_population + sum(dp))

if __name__ == "__main__":
    main()
```