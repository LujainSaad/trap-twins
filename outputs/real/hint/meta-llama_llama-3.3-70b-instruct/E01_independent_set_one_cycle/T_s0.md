```python
from collections import defaultdict
import sys

def dfs(node, parent, graph, weights, visited, path):
    visited[node] = True
    path.append(node)
    for neighbor in graph[node]:
        if neighbor == parent:
            continue
        if visited[neighbor]:
            # Found a cycle
            return path[path.index(neighbor):]
        cycle = dfs(neighbor, node, graph, weights, visited, path)
        if cycle:
            return cycle
    path.pop()
    return None

def solve(n, weights, edges):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    visited = [False] * n
    path = []
    cycle = dfs(0, -1, graph, weights, visited, path)

    # Find the maximum weight in the cycle
    max_weight_in_cycle = max(weights[i] for i in cycle)

    # Find the maximum weight not in the cycle
    max_weight_not_in_cycle = 0
    for i in range(n):
        if i not in cycle:
            max_weight_not_in_cycle = max(max_weight_not_in_cycle, weights[i])

    # Find the maximum weight in the cycle that is not adjacent to the maximum weight in the cycle
    max_weight_in_cycle_not_adjacent = 0
    for i in cycle:
        if weights[i] != max_weight_in_cycle:
            is_adjacent = False
            for neighbor in graph[i]:
                if neighbor == cycle[(cycle.index(i) - 1) % len(cycle)] or neighbor == cycle[(cycle.index(i) + 1) % len(cycle)]:
                    if weights[neighbor] == max_weight_in_cycle:
                        is_adjacent = True
                        break
            if not is_adjacent:
                max_weight_in_cycle_not_adjacent = max(max_weight_in_cycle_not_adjacent, weights[i])

    return max(max_weight_in_cycle + max_weight_not_in_cycle, max_weight_in_cycle_not_adjacent + max_weight_not_in_cycle)

def main():
    n = int(input())
    weights = list(map(int, input().split()))
    edges = [tuple(map(lambda x: int(x) - 1, input().split())) for _ in range(n)]
    print(solve(n, weights, edges))

if __name__ == "__main__":
    main()
```