```python
import sys

def read_ints():
    return map(int, sys.stdin.readline().split())

def read_int():
    return int(sys.stdin.readline())

def dfs(graph, fun, node, parent):
    """
    Perform a depth-first search to calculate the maximum fun.

    Args:
    graph (list): The adjacency list representation of the graph.
    fun (list): The fun values for each node.
    node (int): The current node.
    parent (int): The parent of the current node.

    Returns:
    tuple: A tuple containing the maximum fun including and excluding the current node.
    """
    include = fun[node]
    exclude = 0

    for child in graph[node]:
        if child != parent:
            child_include, child_exclude = dfs(graph, fun, child, node)
            include += child_exclude
            exclude += max(child_include, child_exclude)

    return include, exclude

def main():
    n = read_int()
    fun = list(read_ints())

    graph = [[] for _ in range(n)]
    for _ in range(n - 1):
        u, v = read_ints()
        u -= 1
        v -= 1
        graph[u].append(v)
        graph[v].append(u)

    include, exclude = dfs(graph, fun, 0, -1)
    print(max(include, exclude))

if __name__ == "__main__":
    main()
```