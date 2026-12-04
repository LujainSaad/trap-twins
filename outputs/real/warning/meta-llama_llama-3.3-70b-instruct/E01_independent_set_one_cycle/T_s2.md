```python
import sys

def read_ints():
    return list(map(int, sys.stdin.readline().split()))

def read_int():
    return int(sys.stdin.readline())

def main():
    n = read_int()
    weights = read_ints()

    graph = [[] for _ in range(n)]
    for _ in range(n):
        u, v = read_ints()
        graph[u-1].append(v-1)
        graph[v-1].append(u-1)

    max_weight = 0
    visited = [False] * n

    def dfs(node, parent):
        nonlocal max_weight
        max_weight_with_tower = weights[node]
        max_weight_without_tower = 0

        for child in graph[node]:
            if child != parent:
                child_max_weight_with_tower, child_max_weight_without_tower = dfs(child, node)
                max_weight_with_tower += child_max_weight_without_tower
                max_weight_without_tower += max(child_max_weight_with_tower, child_max_weight_without_tower)

        max_weight = max(max_weight, max_weight_with_tower, max_weight_without_tower)
        return max_weight_with_tower, max_weight_without_tower

    dfs(0, -1)
    print(max_weight)

if __name__ == "__main__":
    main()
```