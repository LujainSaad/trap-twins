```python
import sys

def dfs(node, parent):
    """Perform DFS from the given node and return the maximum population with and without a tower."""
    max_with_tower = weights[node]
    max_without_tower = 0
    for child in graph[node]:
        if child != parent:
            child_with_tower, child_without_tower = dfs(child, node)
            max_with_tower += child_without_tower
            max_without_tower += max(child_with_tower, child_without_tower)
    return max_with_tower, max_without_tower

def main():
    """Read input, build the graph, and find the maximum population."""
    global weights, graph
    n = int(sys.stdin.readline())
    weights = list(map(int, sys.stdin.readline().split()))
    graph = [[] for _ in range(n)]
    for _ in range(n - 1):
        u, v = map(int, sys.stdin.readline().split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)
    max_with_tower, max_without_tower = dfs(0, -1)
    print(max(max_with_tower, max_without_tower))

if __name__ == "__main__":
    main()
```